import (
	"slices"
)
func groupAnagrams(strs []string) [][]string {
	m := make(map[string][]string)
	res := make([][]string,0, len(m))
	for _, s:=range(strs){
		chars := []rune(s)
		slices.Sort(chars)
		sortedS := string(chars)
		m[sortedS] = append(m[sortedS], s)
	}
	for _, r:= range(m){
		res = append(res, r)
	}
	return res
}
