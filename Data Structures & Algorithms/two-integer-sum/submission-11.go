func twoSum(nums []int, target int) []int {
	seen:=make(map[int]int)
    for i, n := range(nums){
		diff := target - n
		if prevInd,ok:=seen[diff];ok{
			return []int{prevInd, i}
		}
		seen[n] = i
	}
	return nil
}
