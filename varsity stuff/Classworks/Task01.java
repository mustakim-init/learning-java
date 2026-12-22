//Making of a division calculator
import java.util.Scanner;
public class Task01{
  public static void main(String [] args){
    Scanner in = new Scanner(System.in);
    int x = in.nextInt();
    int y = in.nextInt();
    if(y==0){
      System.out.println("Cannot divide with zero");
    }
    else{
      System.out.println(x/y);
    }
  }
}