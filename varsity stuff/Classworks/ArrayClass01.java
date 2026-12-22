public class ArrayClass01{
  public static void main(String [] args){
    String s = "Hello";
    char [] arr = s.toCharArray();
    for (int i=0;i<arr.length;i++){
      System.out.print(arr[i]+" ");
    }
  }
}