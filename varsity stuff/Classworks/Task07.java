import java.util.Scanner;
public class Task07{
  public static void main(String [] args){
    Scanner sc = new Scanner(System.in);
    double total_bill = 0;
    for (int flat=1; flat<=4; flat++){
      double six_months_bill = 0;
      for (int month=1;month<=6;month++){
        int units = sc.nextInt();
        double monthly_bill = 0;
        if (units<=100){monthly_bill = 5*units;}
        else if(units<=300){monthly_bill = 8*units;}
        else{monthly_bill = 12*units;}
        if (monthly_bill>4000){System.out.println("High Usage Warning.");}
        six_months_bill = six_months_bill + monthly_bill;
      }
      total_bill = total_bill + six_months_bill;
    }
    System.out.println(total_bill);
  }
}