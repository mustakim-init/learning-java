import java.util.Scanner;

public class HomeTask5 {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        String s = sc.nextLine();

        int i = s.length() - 1;

        // skip the spaces at the end of the sentence
        while (i >= 0 && s.charAt(i) == ' ') {
            i--;
        }

        // i is now on the last letter, so count until the space before the word
        int count = 0;
        while (i >= 0 && s.charAt(i) != ' ') {
            count++;
            i--;
        }

        System.out.println(count);
    }
}
