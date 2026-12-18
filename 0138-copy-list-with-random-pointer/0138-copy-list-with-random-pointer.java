/*
// Definition for a Node.
class Node {
    int val;
    Node next;
    Node random;

    public Node(int val) {
        this.val = val;
        this.next = null;
        this.random = null;
    }
}
*/

class Solution {
    public Node copyRandomList(Node head) {
        //Using Hashmap to keep record of curr with its deep copy node

        if(head == null)
            return null;

        Map<Node, Node> record = new HashMap<>();

        for(Node curr = head; curr!=null; curr=curr.next)
        {
            record.put(curr, new Node(curr.val));
        }

        for(Node curr = head; curr!=null; curr=curr.next)
        {
            Node copy = record.get(curr);
            copy.next = record.get(curr.next);
            copy.random = record.get(curr.random);
        }

        return record.get(head);
    }
}