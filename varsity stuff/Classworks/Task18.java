import java.util.Arrays;
public class Task18{
  public static void main(String [] args){
    int [] farcry = {5,2,4,6,1};
    System.out.println(Arrays.toString(farcry));
    int [] arthur = new int [farcry.length];
    for(int i=0;i<farcry.length;i++){
      arthur[i] = farcry[i];
    }
    System.out.println(Arrays.toString(arthur));
    farcry[4] = 7;
    System.out.println(Arrays.toString(farcry));
    System.out.println(Arrays.toString(arthur));
  }
}