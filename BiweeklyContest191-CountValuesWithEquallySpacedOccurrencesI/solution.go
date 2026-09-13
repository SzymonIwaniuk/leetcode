func countSpecialIntegers(nums []int) int {
	// integer array nums
	// x is special if appears 3 times
	//
	hash_table := make(map[int][3]int)
	n := len(nums)

	for i := 0; i < n; i++ {
		num := nums[i]
		val, ok := hash_table[num]

		if ok {
			if val[1] == -1 {
				continue
			} else if val[2] == 1 {
				hash_table[num] = [3]int{i, i - val[0], 2}
			} else {
				if val[1] != i-val[0] {
					hash_table[num] = [3]int{i, -1, val[2]}
				} else {
					hash_table[num] = [3]int{i, val[1], val[2] + 1}
				}
			}

		} else {
			hash_table[num] = [3]int{i, 0, 1}
		}

	}

	cnt := 0
	for _, el := range hash_table {
		if el[2] == 3 && el[1] != -1 {
			cnt += 1
		}
	}

	return cnt
}
