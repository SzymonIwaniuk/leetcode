func checkValidString(s string) bool {
	//
	//
	// DP approach
	// f(openCnt, i)
	// openCnt = number of currently open parentheses
	// i = current index in string s
	// 1 If s[i] == ')' or s[i] == '(', resolve like a normal valid parenthesis question
	// 2 If s[i] == '*', change it to '(', ')', or '""' and explore those 3 sub results save to the memo map
	// 3 End condition return true if we achieve 0 openCnt at i == len(s)
	// Time Complexity O(n^2)
	// Space Complexity O(n^2)

	n := len(s)
	dp := make([][]int, n+1)
	for i := 0; i < n+1; i++ {
		dp[i] = make([]int, n+1)
	}

	var rec func(openCnt, i int) bool

	rec = func(openCnt, i int) bool {
		if openCnt < 0 {
			return false
		}

		if dp[openCnt][i] != 0 {
			if dp[openCnt][i] == 1 {
				return true
			} else {
				return false
			}
		}

		if i == n {
			return openCnt == 0
		}

		res := false
		if s[i] == ')' {
			res = rec(openCnt-1, i+1)
		} else if s[i] == '(' {
			res = res || rec(openCnt+1, i+1)
		} else {
			res = res || rec(openCnt+1, i+1) || rec(openCnt-1, i+1) || rec(openCnt, i+1)
		}

		if res {
			dp[openCnt][i] = 1
		} else {
			dp[openCnt][i] = -1
		}

		return res
	}

	return rec(0, 0)

	// Think about O(n) greddy
}
