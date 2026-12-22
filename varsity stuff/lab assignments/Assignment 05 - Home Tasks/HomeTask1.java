import java.util.Scanner;

public class HomeTask1 {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.print("Message: ");
        String s = sc.nextLine();

        // 0 is the default PIN in case the sentence has no 2 digit number
        int pin = 0;

        for (int i = 0; i < s.length() - 1; i++) {
            char a = s.charAt(i);
            char b = s.charAt(i + 1);

            // a number needs two digits side by side
            if (a >= '0' && a <= '9' && b >= '0' && b <= '9') {
                int value = (a - '0') * 10 + (b - '0');

                if (value > pin) {
                    pin = value;
                }
            }
        }

        System.out.println("2-Digit PIN: " + pin);
    }
}
