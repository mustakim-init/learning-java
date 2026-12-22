public class Task11{
  public static void main(String [] args){
    int n = 12345;
    int temp = n;
    int digits = 0;
    int sum = 0;
    while(temp!=0){
      temp = temp/10;
      digits++;
    }
    int divisor = (int) Math.pow(10,digits-1);
    while (n!=0){
      int first_digit = n/divisor;
      n = n%divisor;
      divisor/=10;
      sum += first_digit;
    }
    System.out.println(sum);
  }
}