func maxDepthAfterSplit(seq string) []int {
	// n = seq.size
	// O(n^2) = 10^8 <- too much
	// focus on O(n)
	// n = len(seq)
	// res = [0] * n
	// stack = []
	// level = 0

	// for i in range(n):
	//     if seq[i] == "(":
	//         stack.append((seq[i], i))
	//         level += 1
	//     if seq[i] == ")" and stack[-1][0] == "(":
	//         _, idx = stack.pop()
	//         if level % 2 == 0:
	//             res[i] = 0
	//             res[idx] = 0
	//         else:
	//             res[i] = 1
	//             res[idx] = 1

	//         level -= 1

	// return res
	n := len(seq)
	res := make([]int, n)
	level := 0

	type Tuple struct {
		idx int
		par byte
	}

	var stack []Tuple

	for i := 0; i < n; i++ {
		if seq[i] == '(' {
			t := Tuple{
				idx: i,
				par: '(',
			}
			stack = append(stack, t)
			level++
		}

		if seq[i] == ')' && stack[len(stack)-1].par == '(' {
			t := stack[len(stack)-1]
			stack = stack[:len(stack)-1]

			if level%2 == 0 {
				res[i] = 0
				res[t.idx] = 0
			} else {
				res[i] = 1
				res[t.idx] = 1
			}

			level -= 1

		}
	}
	return res
}
