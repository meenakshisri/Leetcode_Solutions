/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode() : val(0), next(nullptr) {}
 *     ListNode(int x) : val(x), next(nullptr) {}
 *     ListNode(int x, ListNode *next) : val(x), next(next) {}
 * };
 */
class Solution {
public:
    void reorderList(ListNode* head) {
                //1. Find midpoint using slow and fast pointers.
        //2. reverse 2nd half of the list
        //3. Merge [1st half + reversed(2nd half)]

        ListNode* slow = head;
        ListNode* fast = head;

        while(fast != NULL && fast->next != NULL)
        {
            slow = slow->next;
            fast = fast->next->next;
        }      
       
        //Reverse list from slow node
        ListNode* second = slow->next;
        slow->next = NULL;

        ListNode* curr = second;
        ListNode* prev = NULL;

        while(curr!= NULL)  
        {
            ListNode* tmp = curr->next;
            curr->next = prev;
            prev = curr;
            curr = tmp;
        }

        second = prev;
        ListNode* first = head;

        while(second != NULL)
        {
            ListNode* tmp1 = first->next;
            ListNode* tmp2 = second->next;

            first->next = second;
            second->next = tmp1;
            first = tmp1;
            second = tmp2;
        }
    }
};