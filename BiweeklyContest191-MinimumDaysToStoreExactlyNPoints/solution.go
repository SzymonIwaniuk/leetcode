func minDays(n int) int {
	const inf = 1 << 30
	dp := make([]int, n+1)

	for i := 1; i <= n; i++ {
		dp[i] = inf
	}

	dp[0] = 0
	for k := 1; ; k++ {
		val := k * (k + 1) / 2

		if val > n {
			break
		}
		cost := k + 1

		for i := val; i <= n; i++ {
			if dp[i-val]+cost < dp[i] {
				dp[i] = dp[i-val] + cost
			}
		}

	}

	return dp[n] - 1
}
