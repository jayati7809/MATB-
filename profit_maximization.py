def max_profit(prices):
    """
    Calculate max profit with unlimited transactions using DP.
    prices: list of closing prices
    """
    if not prices:
        return 0

    n = len(prices)
    dp = [[0, 0] for _ in range(n)]
    dp[0][0] = 0           # No stock in hand
    dp[0][1] = -prices[0]  # Holding stock

    for i in range(1, n):
        dp[i][0] = max(dp[i-1][0], dp[i-1][1] + prices[i])  # sell or rest
        dp[i][1] = max(dp[i-1][1], dp[i-1][0] - prices[i])  # buy or rest

    return dp[-1][0]  # max profit without holding stock at end
