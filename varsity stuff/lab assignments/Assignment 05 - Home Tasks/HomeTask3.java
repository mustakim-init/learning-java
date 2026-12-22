import java.util.Scanner;

public class HomeTask3 {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.println("Names of the spells:");

        String largest = "";
        int power = 0;

        while (sc.hasNext()) {
            String word = sc.next();

            // the ceremony ends when "stop" is whispered
            if (word.equals("stop")) {
                break;
            }

            // keep only the letters of the spell
            String clean = "";
            for (int i = 0; i < word.length(); i++) {
                char c = word.charAt(i);

                if ((c >= 'a' && c <= 'z') || (c >= 'A' && c <= 'Z')) {
                    clean = clean + c;
                }
            }

            clean = clean.toUpperCase();

            // power level is the sum of the ASCII values of its letters
            int score = 0;
            for (int i = 0; i < clean.length(); i++) {
                score = score + clean.charAt(i);
            }

            // strictly longer, so if two spells have the same length the first one stays
            if (clean.length() > largest.length()) {
                largest = clean;
                power = score;
            }
        }

        System.out.println("Largest Spell : " + largest);
        System.out.println("Power Level : " + power);
    }
}
