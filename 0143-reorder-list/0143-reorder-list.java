/**
 * Definition for singly-linked list.
 * public class ListNode {
 *     int val;
 *     ListNode next;
 *     ListNode() {}
 *     ListNode(int val) { this.val = val; }
 *     ListNode(int val, ListNode next) { this.val = val; this.next = next; }
 * }
 */
class Solution {
    public void reorderList(ListNode head) {

        //1. Find midpoint using slow, fast ptrs
        ListNode slow =head, fast = head;

        while(fast!=null && fast.next!=null)
        {
            slow = slow.next;
            fast = fast.next.next;
        }

        ListNode second = slow.next;
        slow.next = null;

        //2.Reverse second
        ListNode prev = null;
        ListNode curr = second;
        ListNode tmp = null;

        while(curr!=null)
        {
            tmp = curr.next;
            curr.next = prev;
            prev = curr;
            curr = tmp;
        }

        second = prev; //Updating head of second list which is reversed now

        ListNode first = head; //Head of 1st list

        //3. Start merging both lists - first and second , one by one

        while(second != null) //As second list would be smaller or equal to first
        {
            ListNode temp1 = first.next;
            ListNode temp2 = second.next;

            first.next = second;
            second.next = temp1;

            first = temp1;
            second = temp2;
        }



    }
}