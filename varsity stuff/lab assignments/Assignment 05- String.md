

| LAB ASSIGNMENT \# 05 |
| :---: |

---

**String**  
---

![][image1]

**CSE110 \| Programming Language I**

|  | LAB TASKS | HOME TASKS |
| ----- | :---: | :---: |
| **CODING** | **06** | **05** |
| **TRACING** | **01** | **02** |

**NOTE: You need to submit only the Home Tasks. Submit all the Flowchart or Tracing tasks hand drawn or handwritten, respectively to your Lab Instructors before the next lab. Submit all the Homework Coding Tasks in the Google Form shared on buX.**

**LAB TASKS**  
**\[NO NEED TO SUBMIT\]**

**`Question: 1`**  
`The gaming community has updated its gift card redemption process to prevent increasing theft incidents. From now on, when a player receives a redeem code from the seller, the actual code that must be entered on the redemption platform is obtained by changing the case of every vowel in the original code: any uppercase vowel (A, E, I, O, U) must become lowercase, and any lowercase vowel (a, e, i, o, u) must become uppercase, while all other characters (consonants, numbers, special symbols, etc.) must remain exactly the same. You are required to write a complete Java program that reads a single line containing the original code entered by the user and outputs the transformed code that can be directly used for successful redemption.`

| `Sample Input` | `Sample Output` |
| ----- | ----- |
| `Code: 9Abe-Coal-69UK-420i` | `Redeemable Code: 9abE-COAl-69uK-420I` |

**`Question: 2`**  
`At BRAC University, the CSE110 Student Tutors (STs) prepared  a unique puzzle for the upcoming lab exam. They explain that Professor McGonagall from Harry Potter had recently visited their department and, during her session, wrote two strings on the whiteboard.`  
`The STs tell the students:`  
**`“Professor McGonagall mentioned that these two strings share a common beginning.Your task is to find the longest common prefix between them.”`**  
`Now the STs want you to uncover this longest common prefix hidden between the given two strings, meaning: the longest sequence of characters that appears at the beginning of the given strings.`

| `Sample Input` | `Sample Output` |
| ----- | ----- |
| `String1:Flower String2:Flow` | `Flow` |
| `String1:Car String2:Racecar` | `There is no common prefix between the input strings.`  |

**`Question: 3`**

`While searching Hopper’s cabin, you find a torn page from his investigation notes. Half the message is missing, and the remaining text is scrambled together into a single string. Hopper left clues in the margins that tell you exactly which part of the string you need to extract in order to reconstruct the important information. Your job is to manually slice the string, to rebuild Hopper’s original message.`

| `Sample Input` | `Sample Output` |
| ----- | ----- |
| `text: d3mgxHopperwasHere7bq startIndex: 5 endIndex: 17` | `HopperwasHere` |

**`Question: 4`**

`You are creating an application for social media users. Often, when users type content or create hashtags, they may accidentally repeat letters in words and use unusual special characters instead of spaces, making the text hard to read. Your task is to develop a program that can clean up these hashtags. The program should first read a string from the user, which may contain multiple words separated by a user specified character. Next, it should read the character that separates the words in the string and use it to split the string into individual words. For each word, the program should remove any duplicate letters while keeping only the first occurrence of each letter. Finally, the program should print all the cleaned words.`

| `Sample Input` | `Sample Output` |
| ----- | ----- |
| `Codingggg-is-funnnn -`  | `The words are: Coding is fun` |
| `Soociial#Meddiiaa #` | `The words are: Social Media` |

**`Question: 5`**

`A scrambled message has come through the static on the Hawkins radio. Dustin believes it’s a secret transmission from Eleven, but it has been encoded using a strange Upside Down cipher. You need to write code that can decipher the message from the Upside Down so that it is readable in Hawkins. Every character in the Upside Down has been shifted +1 in ASCII.`

`For example:`

* `‘b’ in the Upside Down means ‘c’ in Hawkins`  
* `‘z’ in the Upside Down means ‘a’ in Hawkins`

`However, there are a few extra rules that must be applied based on the table below:`

| `Upside Down` | `Hawkins` |
| :---: | :---: |
| `^` | `v` |
| `3` | `e` |
| `@` | `a` |
| `_` | `space` |

`NOTE: You can assume that there will be no other characters except those listed above and the 26 lowercase English letters.`

| `Sample Input` | `Sample Output` |
| :---- | :---- |
| `Upside Down: ^3bm@_hr_bnlhmf` | `Hawkins: vecna is coming` |
| `Upside Down: lzw_@mc_gnkkx_hr_rstbj` | `Hawkins: max and holly is stuck` |

**`Question: 6`**

`BRACU’s Connect marks entry system has a bug that causes every student’s mark to be stored as a string instead of a number. For example, if a faculty member enters the mark 85, the system stores it as "85". Now you have to design a java program which will convert this string value back into its correct integer form before adding the mark to the grade sheet. Then print the grade. You are only allowed to use .length(), .charAt(), loops, and basic arithmetic operations. [No need to take user-input]`

* `Marks between 90 to 100 is Grade A`  
* `Marks between 80 to 89 is Grade A-`  
* `Marks between 70 to 79 is Grade B`  
* `Marks between 60 to 69 is Grade C`  
* `Marks between 50 to 59 is Grade D`  
* `Less than 50 is Grade F`

| `Sample Input` | `Sample Output` |
| ----- | ----- |
| `“55”` | `D` |
| `“88”` | `A-` |
| `“101”` | `Invalid Mark` |

**`Question: 7`**

`Trace the following code, create a tracing table and write the outputs.`

| `1` | `public class HWTracing01 {`   |
| :---: | :---- |
| `2` |     `public static void main(String[] args) {` |
| `3` |         `int x = 0, y = 0;` |
| `4` |         `String sum = "0";` |
| `5` |         `double p;` |
| `6` |         `while (x < 9) {` |
| `7` |             `y = x / 2;` |
| `8` |             `while (y < x) {` |
| `9` |                 `p = (x + 5.0) / 2;` |
| `10` |                 `sum = (sum + 2) + x + "y * 2" + (int) p ;` |
| `11` |                 `System.out.println(sum);` |
| `12` |                 `y = y + 1;` |
| `13` |             `}` |
| `14` |             `x = x + 2;` |
| `15` |             `if (x > 5) {` |
| `16` |                 `sum = "2";` |
| `17` |             `} else {` |
| `18` |                 `sum += "3";` |
| `19` |             `}` |
| `20` |         `}` |
| `21` |     `}` |
| `22` | `}` |

**`HOME TASKS`**  
**`Question: 1`**  
`A secret meeting of agents is scheduled, and entry requires a 2-digit PIN. To keep the PIN confidential, the mission leader has hidden it inside a sentence. The rule is simple: the largest two-digit number present in the sentence will serve as the PIN.`  
`You, being the only Java programmer in the team, are tasked with writing a Java program that:`

* `Takes a sentence (a single line of text) as input from the user.`  
* `Scans the entire sentence to find all two-digit numbers (from 00 to 99) embedded within it.`  
* `Identifies the highest (maximum) two-digit number among them.`  
* `Outputs that number as the PIN.`  
* `If no two-digit number is found in the sentence, the program should output 0 as the default PIN.`

| `Sample Input` | `Sample Output` |
| ----- | ----- |
| `Message: Class will start at 14:00. Room Number: 09B-10L` | `2-Digit PIN: 14` |
| `Message: There will be no class today` | `2-Digit PIN: 0` |

**`Question: 2`**

`Given a string s consisting of printable ASCII characters, reverse only the vowels in the string while keeping all other characters (consonants, spaces, punctuation, etc.) in their original positions. The vowels are defined as 'a', 'e', 'i', 'o', 'u' (both lowercase and uppercase). Return the modified string after reversing the vowels.`

`Note:`

* `Vowels can appear multiple times and in any case.`  
* `The string may contain non-alphabetic characters, which should remain unchanged.`  
* `The string is guaranteed to have a length of at least 1.`

| `Sample Input` | `Sample Output` |
| ----- | ----- |
| `Brac University` | `Bric enivUrsaty` |
| `AEIOU` | `UOIEA` |

**`Question: 3`**  
`In the magical world of Harry Potter, the Sorting Hat wants to find the most "powerful" (longest) spell name from several one word spells that students whisper during the Sorting Ceremony. Each student whispers a spell one by one. The students keep whispering spells one by one until one of them shouts “stop”(case-sensitive), which signals the Sorting Hat to stop listening. However, some students are mischievous and add weird symbols, extra spaces, or uppercase letters to confuse the Sorting Hat.The Sorting Hat will Ignore all non-letter characters (keep only uppercase letters and lowercase letters), then it will convert it to Upper case letters.`

`Find the longest spell name whispered and If two spell names are the same length, choose the first one whispered. Also, calculate the power level of the spell as the sum of ASCII values of its letters.`

| `Sample Input` | `Sample Output` |
| ----- | ----- |
| `Names of the spells: Ac##cioLumos 99Expe**lliarmus* 56Crucio56stop` | `Largest Spell : EXPELLIARMUS Power Level : 923`  |
| `Names of the spells: E piskey Engorgio123  stop` | `Largest Spell : ENGORGIO Power Level : 602`  |

**`Question: 4`**

`The media team is preparing for the massive upcoming match between Real Madrid and Bayern Munich. Fans from around the world have submitted short prediction messages through a web form. Each message mentions one or both teams, and your task is to analyze these predictions to help journalists prepare match statistics. Your program will process one fan message and determine:` 

* `Which team is mentioned more (Madrid or Bayern)`  
* `Whether the fan thinks the game will be close or one-sided based on specific keywords (Close and Destroy)`  
* `Whether the message contains positive or negative sentiment for the teams (Based on the keywords)`

**`NOTE: You can assume there will be no characters other than the english alphabets A-Z, a-z, space, ! and .`**

| `Sample Input` | `Sample Output` |
| ----- | ----- |
| `Fan Message: I think Madrid will score first but Bayern has a strong squad. It will be a close one! Hala MADRID!` | `Madrid Supporter Fan expect a close match` |
| `Fan Message: Madrid has lot of stars and can win. However Bayern can be the dark horse here.` | `Neutral Hard to read the fan sentiment`  |
| `Fan Message: Bayern has Kompany so they are going to destroy Madrid. Lastly Bayern is going to be the champion this time!` | `Bayern Supporter Fan expects a dominating victory!`  |
| `Explanation Sample Case-1: In the message we can find Madrid twice and Bayern once, Therefore the fan is Madrid supporter. And there is the keyword close so the message shows Fan expects a close match` |  |

**`Question: 5`**

`You are given a string that consists of one or more words separated by spaces. Your task is to determine and return the length of the last word in the string. A word is defined as a maximal sequence of consecutive non-space characters.`  
`Note:`

* `The string may contain leading spaces, trailing spaces, or multiple spaces between words.`  
* `The string is guaranteed to contain at least one word.`  
* `The string consists only of English letters and spaces.`

| `Sample Input` | `Sample Output` |
| ----- | ----- |
| `Hello World` | `5` |
| `A Blessing in Disguise` | `8` |

**`Question: 6`**

`Trace the following code, create a tracing table and write the outputs.`

| `1` | `public class HWTracing02{`   |
| :---: | :---- |
| `2` |     `public static void main(String[] args) {` |
| `3` |         `int test = 1;` |
| `4` |         `int j = 0, k = 100;` |
| `5` |         `while (k > 0){`    |
| `6` |             `String s = "-->" + (k - 5) + "<--";` |
| `7` |             `while (j < k ){` |
| `8` |                 `test = k - j + 11;` |
| `9` |                 `s = 1 + test / 3 + s + 4 + 3;` |
| `10` |                 `System.out.println(s);` |
| `11` |                 `j += 10;` |
| `12` |                 `s = "<--" + (j - 5) + test + "-->";` |
| `13` |             `}` |
| `14` |             `k -= 10;` |
| `15` |         `}` |
| `16` |     `}` |
| `17` | `}` |

**`Question: 7`**

`Trace the following code, create a tracing table and write the outputs.`

| 1 | public class tracing1{ |
| :---: | :---- |
| **2** |    **public static void main(String\[\] args) {** |
| **3** |        **String s \= "CSE110";** |
| **4** |        **int count \= 0;** |
| **5** |        **for (int i \= 1; i \< 3; i++) {** |
| **6** |            **for (int j \= 0; j \< 4; j++) {** |
| **7** |                **if (j \== 2\) {** |
| **8** |                    **continue;** |
| **9** |                **}** |
| **10** |                **s \+="-" \+ (i\*3.0) \+ ":" \+ (int)(j/2.0);**  |
| **11** |                **System.out.println(s);** |
| **12** |                **count++;** |
| **13** |                **if (count \== 6\) {** |
| **14** |                    **break;** |
| **15** |                **}** |
| **16** |            **}** |
| **17** |            **if (count \== 6){** |
| **18** |                **break;**  |
| **19** |            **}** |
| **20** |            **if (i % 2 \!= 0\) {** |
| **21** |                **s \+= "\*";** |
| **22** |            **}** |
| **23** |        **}** |
| **24** |    **}** |
| **25** | **}** |

**`UNGRADED TASKS`**  
**`Question: 1`**  
`You are a secret agent tasked with encoding messages for secure transmission. To encode a message, you are given two strings: the message (the original text to send) and the key (a secret key phrase). Create the encoded string by merging the characters from the message and the key alternately, starting with the first character of the message. If one string is longer than the other, append the remaining characters from the longer string to the end of the encoded string. Return the encoded string.`  
`Note:`

* `Both strings consist of printable ASCII characters (may include letters, digits, spaces, or punctuation).`  
* `The strings can be of different lengths.`

| `Sample Input` | `Sample Output` |
| :---- | :---- |
| `Message: secret Key: agent` | `sagecrenett Explanation: Merging alternately: 's' (from message) + 'a' (from key) + 'e' (message) + 'g' (key) + 'c' (message) + 'e' (key) + 'r' (message) + 'n' (key) + 'e' (message) + 't' (key) + 't' (message remaining).` |
| `Message: hello Key: worldwide` | `hweolrllodwide Explanation: Merging alternately until "hello" ends, then appending the remaining "wide" from "worldwide".` |

**`Question: 2`**  
`In the world of Stranger Things, mysterious signals have begun appearing near Hawkins, and Eleven discovers that they are coming from the Upside Down. These signals are made of strange glowing energy pulses, each represented by a single character. While exploring, Eleven records how many times each pulse appears, but the Upside Down transmits this information in a compressed format.`

`The signals follow a pattern: whenever a pulse repeats, the Upside Down sends it as k[c], where k is a positive integer indicating how many times the pulse occurred, and c is the single-character pulse symbol. Several such patterns may appear in a row, such as 3[x]4[e]2[d].`

`Now Eleven needs your help to decode this encoded signal and reconstruct the exact sequence of pulses being sent from the other dimension. Your task is to take the encoded string and expand it into the complete signal.`

`Input Format:`

* `The input consists of a single encoded string.`

* `Each encoded segment is in the form k[c], where k is a positive integer and c is a single-character energy pulse.`

* `Multiple segments may appear consecutively (e.g., 2[h]5[o]1[p]).`

* `You must return the fully decoded pulse sequence.`

| `Sample Input` | `Sample Output` |
| :---- | :---- |
| `2[h]5[o]1[p]` | `hhooooop` |

**`Question: 3`**  
`A mysterious traveler embarked on a journey to a faraway island known for its strange magical properties. On this island, he discovered countless magical words, each carrying a hidden score that determines one’s fate.`

`According to the island’s ancient rule:`

`“The score of a word is the sum of the absolute differences between the ASCII values of every pair of adjacent characters in that word.”`

`If the score of a magical word is divisible by 5, the traveler will be able to leave the island safely and return home.`  
`But if the score is not divisible by 5, he will remain trapped on the island forever.`

`Your task is to help the traveler determine his fate.`

| `Sample Input` | `Sample Output` |
| :---- | :---- |
| `Input: s = "zaz"`  | `Hurray! The mysterious traveler is going home!! Explanation: The ASCII values of the characters in s are: 'z' = 122, 'a' = 97.  So, the score of s would be |122 - 97| + |97 - 122|  = 25 + 25 = 50.  Since 50 is divisible by 5, the traveler will return home safely.`  |
| `Input: s = “hello”` | `Oh no!! The mysterious traveler will be stuck on the island!! Explanation:The ASCII values of the characters in s are: 'h' = 104, 'e' = 101, 'l' = 108, 'o' = 111. So, the score of s would be |104 - 101| + |101 - 108| + |108 - 108| + |108 - 111| =  3 + 7 + 0 + 3 = 13. Since 13 is not divisible by 5, the traveler will remain stuck on the island.` |

**`Question: 4`**

`You are playing a magic-battle game against Doctor Doom whose health starts at 100. You will be given 5 chances to cast a spell. Each spell is entered as a String. Now, these are the rules of this game:`

1. `If the total ASCII value of the whole spell is odd, Doctor Doom loses 50 health, but if it is even, Doctor Doom gains 25 health`  
2. `If the spell length is less than 3 characters, it is considered a “weak spell” and Doom instantly gains 10 health (ignore odd/even rule for that round).`  
3. `If the ASCII total is also divisible by 3, Doom activates a shield and gains an extra 10 health (this applies after the above rule).`  
4. `Doom’s health can never go above 200. If it does, set it back to 200.`

`After all five spells are processed, print “You won” if his health is 0 or below; otherwise print “You Lost”. . You are only allowed to use .length(), .charAt()`

| `Sample Input` | `Sample Output` |
| :---- | :---- |
| `Expelliarmus Accio Lumos Expecto Patronum Avada Kedavra`  | `You Lost` |
| `messi Ronaldo neymar mbappe yamal` | `You won` |

**`Question: 5`**

`During your CSE110 lab exam, you and your friend try to communicate secretly. To get this, you decide to use a coded messaging system with your friend but there are some hidden rules which you only shared with your friend:` 

*  `every + adds the previous character again`  
*   `- represents a space`  
*   `# moves the message to a new line`  
*  `% repeats the next character three times`  
*  `. indicates the end of the message and stops decoding.` 

`Additionally, if the program encounters any digits (0–9) or spaces or any other special characters, it should ignore them completely and not include them in the decoded message. Your task is to write a Java program that reads such a coded message character by character and outputs the decoded message according to these rules.`

| `Sample Input` | `Sample Output` |
| :---- | :---- |
| `me+et-me-#after#clas+.`  | `meeet me  after class` |

**`Question: 6`**  
`Write a Java program that takes a string as input and determines whether the string qualifies as  a strong password. A strong password is defined by the following criteria:`

- `The password must be at least 8 characters long.`  
- `The password must contain characters at least one -`   
  * `Uppercase letters (A-Z)`  
  * `Lowercase letters (a-z)`  
  * `Digits (0-9)`  
  * `Special characters (e.g., !, @, #, $, etc.)`  
    

`Print ‘True’ if the password is strong, and ‘False’ otherwise. You may consider any character excluding the alphabet, digit, and space as special characters.`

| `Sample Input` | `Output` |
| :---- | :---- |
| `StrongPass123!` | `True` |
| `Weak123` | `False` |

**`Question: 7`**  
`Write a Java program that takes a sentence as user input and displays the sentence in aLtErNaTiNg CaPs format. Note that, you have to ignore spaces and other punctuations while altering the characters. Also, your new sentence will always start with lowercase letters.` 

| `Sample Input` | `Output` |
| :---- | :---- |
| `Hello World!` | `hElLo WoRlD!` |
| `I love Java String Problems. Those are easy.` | `i LoVe JaVa StRiNg PrObLeMs. ThOsE aRe EaSy.` |

**`Question: 8`**  
`Write a Java program that takes a string as input and reverses the order of words in it.`

| `Sample Input` | `Output` |
| :---- | :---- |
| `CSE110 is easy` | `easy is CSE110`  |
| `Attention please!`  | `please! Attention`  |

[image1]: <data:image/png;base64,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kAE+VCKNQY7IbD28eItxKYYkxxtRTpHYGB7cIsrktlHzzI56nb/I4CudkP+MRvi+QiP898A3hLcMLjQ5Chcv4VmOZ0IJtoQT0gB5hS80XI+wmWTx63iRsCGrxBrUmNpENmLyOUmYcxLncJyHiS3i7XEWETakhyeJiJchsdy++FfQK9TVVJuzx8EcIfwKbsSZcyQ2N46wzqAsiLIVdQkjM8+klRIbmYOvcGwPq8I5AvgLQDE8IawzKINQBKB0k1Vy74NPGrNqDTklGuG/HzTCfw/0JvzHS+mKS4klCCPYs88+e++9995555233357aWnp66+/jm/56tWri4uL77vvvrvuuqusrKyoqOiOO+64//77t23blljJO++8k5eXB2UmTpz4yiuvLFq0CE5uu+22W2+9dfz48W+99dajjz4KN959992jRo2Ckphvi01PnToVboRv58yZ88wzz9zLAFduT8C//vUvqAG6tGDBggcffBAvYhm4/eWXX8YMH5JgpLS2thoMhqSkpEGDBj388MNNTU3vv/8+YVNooEs33XQTtFJQUPDUU08tXbr0lltuufnmm6G38KTQFvQTKocjFNu6dSuUh2eBr6BYVVXVjh07Imw+Hzz1PffcAz2H47x581Cm9AgalYwa94TJXqcR/ntDI3yfAe7tm0u2WL0lSa7SZNdEXUbegpfaOOlb7ndcl37xxRe//vWvgSFo/aLKQoAgKC8vB8UOb/kNN9wwYMCAwYMHqwlKEsrv2bPnhBNO2LBhA+rhtra2008/HUquW7cOfeDXXnsNCvzqV78CVRk3GTDF/ZhjjgHCQG1KbOL6hRdeCKQC3QuiAY75+flXXnmlysx+kDUDWL49CKPNmzePGzduANvZCiskjFfAz9NOOw24GmH71UJtUAYekDAVDQ1hah18RVgCf3Z2NnQPanv33Xfh+jXXXLN+/XqQBccff/yXX34JffjrX/8K1202G6YDybEZfk8++SR0/uOPP+5l9QDh75vwFGh4Y26pOadiUsFznDYs10dohO8zQN+8+/Fus7tI56s0+POM9oKHHlnXy6RHShM2ORze3WHDhqkJqzsjQOfPmjVLZOl0n3322UknnXQs2+8VJ5zBdXRlU1NTQfthnSACkpOTQbvi7suEGfxXX3013AhEQuNfYHFBsAjOP/98LABHqAGEwsiRI1Vm6se7B5pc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>