from config import PROJECT_NAME, MARKETS, STRATEGIES, LIVE_TRADING_ENABLED

def main():
    print("=" * 50)
    print(PROJECT_NAME)
    print("=" * 50)

    print("\nSupported Markets:")
    for market in MARKETS:
        print(f"- {market}")

    print("\nAvailable Strategies:")
    for strategy in STRATEGIES:
        print(f"- {strategy}")

    print(f"\nLive Trading Enabled: {LIVE_TRADING_ENABLED}")


if __name__ == "__main__":
    main()
