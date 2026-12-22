public class Task09{
  public static void main(String [] args){
    
    for(int num=1;num<=1000;num++){
      int cnt = 0;
      for (int i=1;i<=num;i++){
        if (num%i==0){
          cnt++;
        }
      }
      if (cnt==2){System.out.print(num+" ");}
    }
  }
}