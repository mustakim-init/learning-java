import java.util.Arrays;
public class Task19{
  public static void main(String [] args){
    int [] arr = {5,2,1,6,4,3};
    int count = 0;
    for (int i=0; i<arr.length-1;i++){
      for (int j=0; j<arr.length-1-i;j++){
        if(arr[j]<arr[j+1]){
          int temp = arr[j];
          arr[j] = arr[j+1];
          arr[j+1] = temp;
        }
        count++;
      }
    }
    System.out.println(Arrays.toString(arr));
    System.out.println("Loop count: "+count);
  }
}