class Solution {
    public int calPoints(String[] operations) {
        Stack<Integer> stack = new Stack<>();
        for(String op: operations){
            if (op.equals("+")){
                int first = stack.pop();
                int scnd = stack.pop();
                stack.push(scnd);
                stack.push(first);
                stack.push(first+scnd);
            } else if(op.equals("D")){
                int first = stack.peek();
                stack.push(first*2);
            } else if (op.equals("C")){
                stack.pop();
            } else{
                stack.push(Integer.valueOf(op));
            }
        }
        Integer sum = 0;
        System.out.println(stack);
        while(!stack.isEmpty()){
            sum += stack.pop();
        }
        return sum;
    }
}