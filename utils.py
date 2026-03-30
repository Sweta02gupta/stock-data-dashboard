def calculate_summary(df):
    high = df["High"].max()
    low = df["Low"].min()
    avg = df["Close"].mean()

    return {
        "52_week_high": high,
        "52_week_low": low,
        "average_close": avg
    }