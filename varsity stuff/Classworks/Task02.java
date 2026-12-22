import java.util.Scanner;
public class Task02{
  public static void main(String [] args){
    Scanner sc = new Scanner(System.in);
    int n = sc.nextInt();
    int c = 0;
    
     //initialization //condition //steps
    for (int i=1; i<=n; i++){  
      if ((i%4==0 && i%100!=0)||i%400==0){
        System.out.print(i+" ");
        c++;
      } 
    }
    System.out.println("\nTotal number of leap years: "+c);
  }
}