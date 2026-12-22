import java.util.Scanner;
public class Task_Q1{
  public static void main(String [] args){
    Scanner sc = new Scanner(System.in);
    System.out.print("Enter your annual income: ");
    int annual_income = sc.nextInt();
    double provident_fund = annual_income*0.1;
    double taxabe_income = annual_income - provident_fund;
    double tax = 0;
    if (taxabe_income>300000 && taxabe_income<=400000){
      tax = (taxabe_income-300000)*0.05;
    }
    else if (taxabe_income>400000 && taxabe_income<=700000){
      tax = 100000*0.05 + (taxabe_income-400000)*0.10;
    }
    else if (taxabe_income>700000 && taxabe_income<=1100000){
      tax = 100000*0.05 + 300000*0.10 + (taxabe_income-700000)*0.15;
    }
    else if (taxabe_income>1100000 && taxabe_income<=1600000){
      tax = 100000*0.05 + 300000*0.10 + 400000*0.15 + (taxabe_income-1100000)*0.20;
    }
    else if (taxabe_income>1600000){
      tax = 100000*0.05 + 300000*0.10 + 400000*0.15 + 500000*0.20+(taxabe_income-1600000)*0.25;
    }
    
    System.out.printf("Provident Fund (10%%): BDT %.2f\nTaxable Income: BDT %.2f\nTax Payable: BDT %.1f\n",provident_fund,taxabe_income,tax);
  }
}