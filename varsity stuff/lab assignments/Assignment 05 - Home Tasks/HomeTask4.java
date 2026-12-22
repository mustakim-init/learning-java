import java.util.Scanner;

public class HomeTask4 {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.print("Fan Message: ");
        String s = sc.nextLine().toLowerCase();

        // madrid and bayern are both 6 letters long, so one window checks both
        int madrid = 0;
        int bayern = 0;

        for (int i = 0; i + 6 <= s.length(); i++) {
            String word = s.substring(i, i + 6);

            if (word.equals("madrid")) {
                madrid++;
            } else if (word.equals("bayern")) {
                bayern++;
            }
        }

        if (madrid > bayern) {
            System.out.println("Madrid Supporter");
        } else if (bayern > madrid) {
            System.out.println("Bayern Supporter");
        } else {
            System.out.println("Neutral");
        }

        if (s.contains("close")) {
            System.out.println("Fan expect a close match");
        } else if (s.contains("destroy")) {
            System.out.println("Fan expects a dominating victory!");
        } else {
            System.out.println("Hard to read the fan sentiment");
        }
    }
}
