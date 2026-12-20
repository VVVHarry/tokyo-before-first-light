// 36 mm negative and D65 projection. No geometric remapping or image resizing.
// Input is a 16-bit, already displayed sRGB RGB scan from Blender's AgX view.
// Exactly the same density, optics and moving grain apply in the proof and master.
#include <png.h>
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <fstream>
#include <vector>
#include <string>
#include <stdexcept>
#include <cerrno>
#include <iostream>
using namespace std;
using u16=uint16_t;
using u8=uint8_t;
using u32=uint32_t;
using u64=uint64_t;

struct File {
 FILE* ptr;
 File(const char* path,const char* mode):ptr(fopen(path,mode)){
  if(!ptr)throw runtime_error(string("cannot open ")+path+" ("+strerror(errno)+")");
 }
 ~File(){if(ptr)fclose(ptr);}
};
struct Scan{
 int w,h;
 vector<u16> rgb;
 Scan(int a,int b):w(a),h(b),rgb(size_t(w)*h*3){}
 void read(const char* path){
  File f(path,"rb");
  png_structp p=png_create_read_struct(PNG_LIBPNG_VER_STRING,nullptr,nullptr,nullptr);
  png_infop meta=png_create_info_struct(p);
  vector<png_bytep> rows(h);
  if(!p||!meta)throw runtime_error("png init");
  if(setjmp(png_jmpbuf(p))){
   png_destroy_read_struct(&p,&meta,nullptr);throw runtime_error(string("corrupt frame ")+path);
  }
  png_init_io(p,f.ptr);png_set_crc_action(p,PNG_CRC_ERROR_QUIT,PNG_CRC_ERROR_QUIT);
  png_read_info(p,meta);
  if(int(png_get_image_width(p,meta))!=w || int(png_get_image_height(p,meta))!=h ||
      png_get_bit_depth(p,meta)!=16 || png_get_color_type(p,meta)!=PNG_COLOR_TYPE_RGB ||
      png_get_interlace_type(p,meta)!=PNG_INTERLACE_NONE)png_error(p,"Expected 16-bit RGB at the active gate");
  double g=0;
  if(png_get_gAMA(p,meta,&g) && abs(g-.45455)>.003)png_error(p,"unexpected gamma");
 #if __BYTE_ORDER__ == __ORDER_LITTLE_ENDIAN__
  png_set_swap(p);
 #endif
  png_read_update_info(p,meta);
  for(int y=0;y<h;y++)rows[y]=reinterpret_cast<png_bytep>(rgb.data()+size_t(w)*3*y);
  png_read_image(p,rows.data());
  png_read_end(p,nullptr);
  png_destroy_read_struct(&p,&meta,nullptr);
 }
 void png8(const char* path,int H){
  if(H<h||((H-h)&1))throw runtime_error("invalid canvas");
  File f(path,"wb");
  png_structp p=png_create_write_struct(PNG_LIBPNG_VER_STRING,nullptr,nullptr,nullptr);
  png_infop m=png_create_info_struct(p);
  vector<u8> row(w*3);if(!p||!m)throw runtime_error("write init");
  if(setjmp(png_jmpbuf(p))){
   png_destroy_write_struct(&p,&m);throw runtime_error("write proof");
  }
  png_init_io(p,f.ptr);png_set_compression_level(p,4);
  png_set_IHDR(p,m,w,H,8,PNG_COLOR_TYPE_RGB,PNG_INTERLACE_NONE,PNG_COMPRESSION_TYPE_DEFAULT,PNG_FILTER_TYPE_DEFAULT);
  png_set_sRGB_gAMA_and_cHRM(p,m,PNG_sRGB_INTENT_PERCEPTUAL);
  png_write_info(p,m);
  for(int j=0;j<H;j++){
   int y=j-(H-h)/2;
   if(y<0||y>=h)std::fill(row.begin(),row.end(),0);
   else for(int i=0;i<w*3;i++)row[i]=(rgb[y*w*3+i]+128)/257;
   png_write_row(p,row.data());
  }
  png_write_end(p,nullptr);png_destroy_write_struct(&p,&m);
 }
};
struct Random{ // PCG32. No dependence on processor count or batch boundaries.
 u64 state;
 Random(u64 seed):state(0x97bba80ad005ULL+seed*0x9e3779b97f4a7c15ULL){next();next();}
 inline u32 next(){
  u64 a=state;state=state*6364136223846793005ULL+1442695040888963407ULL;
  const u32 b=u32(((a>>18u)^a)>>27u), r=u32(a>>59u);
  return (b>>r)|(b<<((-r)&31));
 }
 inline float gaussian(){
  // Symmetric bounded normal approximation. Twelve 8-bit variates.
  const u32 a=next(),b=next(),c=next();
  u32 d=(a&0x00ff00ff)+(b&0x00ff00ff)+(c&0x00ff00ff);
  d+=((a>>8)&0x00ff00ff)+((b>>8)&0x00ff00ff)+((c>>8)&0x00ff00ff);
  return (float((d>>16)+(d&65535))-1530.f)*(1.f/256.f);
 }
};
struct Grain {
 int w,h;
 vector<float> noise;
 Grain(int a,int b):w(a+2),h(b+2),noise(size_t(w)*h){}
 void expose(Random& rng){
  for(auto& n:noise)n=rng.gaussian();
 }
 float cluster(int x,int y)const{
  const float* a=noise.data()+(y+1)*w+x+1;
  return .9074f*a[0]+.204f*(a[1]+a[-1]+a[w]+a[-w])+.045f*(a[w-1]+a[w+1]+a[-w+1]+a[-w-1]);
 }
};
float clamp01(float x){return min(1.f,max(.0f,x));}
u16 quantize(float x){return u16(clamp01(x)*65535.f+.5f);}
struct Transfer{
 array<float,65536> decode{};
 array<u16,65536> tv{};
 Transfer(){
  for(int i=0;i<65536;i++){
   double c=i/65535.;
   double lin=c<=.04045?c/12.92:pow((c+.055)/1.055,2.4);
   decode[i]=float(lin);
   // BT.709 OETF using the continuous values of alpha and beta.
   constexpr double a=1.09929682680944,b=.018053968510807;
   tv[i]=quantize(float(lin<b?4.5*lin:a*pow(lin,.45)-(a-1.)));
  }
 }
};
static Transfer color;
void expose(Scan& s,int frame,float lens){
 int w=s.w,h=s.h;
 Random rng(u64(frame)*131071+3319829);
 Grain l(w,h),c1(w,h),c2(w,h);l.expose(rng);c1.expose(rng);c2.expose(rng);
 // Film grain is correlated across the emulsion layers. The neutral
 // component is predominant. The physical negative sets particle pitch.
 const float scale=sqrt(float(w)/1280.f);
 const float delta=36.f/(lens*w);
 for(int y=0;y<h;y++)for(int x=0;x<w;x++){
  auto pixel=&s.rgb[(y*w+x)*3];
  float a=pixel[0]/65535.f,b=pixel[1]/65535.f,c=pixel[2]/65535.f;
  float L=a*.2126f+b*.7152f+c*.0722f;
  const float dx=(x+.5f-w*.5f)*delta,dy=(y+.5f-h*.5f)*delta;
  // Residual corner falloff of corrected glass. Approximate cos^4 in the
  // displayed toe/mid range. At 35 mm the extreme corner loses about 0.13 EV.
  const float r2=dx*dx+dy*dy;
  float atten=.169f*r2/(1.f+r2);
  const float protect=1.f-L*L;
  float density=1.f-atten*protect;
  // Shoulder and toe grain response. Middle grey about 1.9/255 at 1280.
  const float bell=clamp01(4.f*L*(1.f-L));
  const float sigma=scale*(.14f+1.32f*sqrt(bell)+.496f*bell)*(1.097f-.223f*L)/255.f;
  float luma=sigma*l.cluster(x,y);
  float rb=sigma*.224f*c1.cluster(x,y),gb=sigma*.141f*c2.cluster(x,y);
  float f[3]={a*density+luma+rb-gb*.67f,b*density+luma+gb*.581f,c*density+luma-rb*1.11f-gb};
  for(int i=0;i<3;i++)pixel[i]=quantize(f[i]);
 }
}
void raw(Scan& s,bool broadcast){
 if(broadcast)for(auto& v:s.rgb)v=color.tv[v];
 if(fwrite(s.rgb.data(),sizeof(u16),s.rgb.size(),stdout)!=s.rgb.size())throw runtime_error("video pipe failed");
}
void calibration(int w,int h){
 // Pure numeric ramp, no project media or illumination involved.
 Scan a(w,h),b(w,h);
 for(int j=0;j<w*h;j++)for(int k=0;k<3;k++)a.rgb[j*3+k]=b.rgb[j*3+k]=u16(32768);
 expose(a,491,10000000.f);expose(b,492,10000000.f);
 double mean=0,var=0,spatial=0,time=0,q=0;
 for(int i=0;i<w*h-1;i++){
  auto get=[](const Scan& t,int ix){return (t.rgb[ix*3+1]-32768)/257.;};
  double z=get(a,i);mean+=z;var+=z*z;spatial+=z*get(a,i+1);time+=z*get(b,i);q++;
 }
 cout<<"sRGB 50%: mean "<<mean/q<<" sigma "<<sqrt(var/q)<<" spatial "<<spatial/var<<" temporal "<<time/var<<"\n";
 double maxerr=0;
 for(int j=0;j<65536;j++){
  double b=color.tv[j]/65535.;
  double value=b<.08124286?b/4.5:pow((b+.09929682680944)/1.09929682680944,1./.45);
  double s=value<=.0031308?12.92*value:1.055*pow(value,1/2.4)-.055;
  maxerr=max(maxerr,abs(s-j/65535.));
 }
 cout<<"transfer round trip worst delta "<<maxerr*255<<" steps of 255\n";
 if(maxerr>.00009||abs(time/var)>.01||abs(mean/q)>.03)throw runtime_error("transfer check");
}
int main(int argc,char** argv){
 try{
  if(argc<4)throw runtime_error("usage: print MODE WIDTH HEIGHT [INPUT FRAME FOCAL_MM [PROOF HEIGHT]]");
  string mode=argv[1];int w=stoi(argv[2]),h=stoi(argv[3]);if(w<1||h<1)throw runtime_error("dimensions");
  if(mode=="calibrate"){calibration(w,h);return 0;}
  Scan s(w,h);
  if(mode=="stream"){
   int frame;float lens;string src;
   while(cin>>frame>>lens){cin.get();getline(cin,src);s.read(src.c_str());expose(s,frame,lens);raw(s,true);}
   return 0;
  }
  if(argc<5)throw runtime_error("missing source");
  s.read(argv[4]);
  if(mode=="check")return 0;
  if(argc<7)throw runtime_error("missing exposure");
  expose(s,stoi(argv[5]),stof(argv[6]));
  if(mode=="proof" && argc==9)s.png8(argv[7],stoi(argv[8]));
  else if(mode=="srgb"||mode=="bt709")raw(s,mode=="bt709");
  else throw runtime_error("unknown output");
 }catch(const std::exception& e){
  cerr<<"print: "<<e.what()<<"\n";return 2;
 }
 return 0;
}
