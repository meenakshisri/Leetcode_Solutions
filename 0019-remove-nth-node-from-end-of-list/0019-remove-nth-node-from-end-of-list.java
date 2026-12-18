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
    public ListNode removeNthFromEnd(ListNode head, int n) {
        
        //Use TWO pointers --> slow and fast ptrs
        //Use dummy node in case head needs to be eliminated
        ListNode dummy = new ListNode(0,head);        
        ListNode slow = dummy;
        ListNode fast = dummy;

        for(int i = 0; i<=n; i++) //running this loop n+1 times as we have an extra dummy node also added and we want slow to stop just before the node to be deleted
        {
            fast = fast.next;
        }

        while(fast!=null)
        {
            slow= slow.next;
            fast = fast.next;
        }

        //slow is at pos just before node to be deleted
        
        slow.next = slow.next.next; //Delete node

        return dummy.next;

    }
}