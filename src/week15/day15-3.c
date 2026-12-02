#include <stdio.h>

int add(int a, int b){
    return a+b;
}
void loadImage(int *width,int *height){
    *width=10;
    *height=20;
}

int main(){
    //normal variable creation
    int num=10;
    //num=add(2,4);

    int *ptr=&num;
    //int bob[]=new int[10]
    int *bob=(int*)malloc((sizeof(int)*10));

    printf("num is: %d ptr: %d\n",num,ptr);
    printf("num is: %d ptr: %d\n",num,*ptr);
    num=13;

    printf("num is: %d ptr: %d\n",num,*ptr);

    int width=0;
    int height=0;
    loadImage(&width,&height);
    printf("width: %d, height=%d",width,height);
    return 0;
}