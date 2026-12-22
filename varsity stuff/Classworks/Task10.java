public class Task10{
  public static void main(String [] args){
    int n = 12345;
    int m = 0;
    while(n!=0){
      int last_digit = n%10;
      n = n/10;
      m = m*10+last_digit;
    }
    System.out.println(m);
  }
}