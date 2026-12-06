func hasDuplicate(nums []int) bool {
    m := make(map[int]int)
	for _, num := range(nums){
		if _, ok := m[num]; ok{
			m[num]++
			return true
		}
		m[num] = 1
	}
	return false
}
