public class Task15{
  public static void main(String [] args){
    String s = "You are such a hypocrite";
    s+=" ";
    String word = "";
    String longest_word = "";
    int longest_length = 0;
    for(int i=0;i<s.length();i++){
      char c = s.charAt(i);
      if(c!=' '){
        word+=c;
      }
      else{
        if(word.length()>longest_length){
          longest_word = word;
          longest_length = word.length();
        }
        word = "";
      }
    }
    System.out.println(longest_word);
  }
}