"""First script to verify the engineering environment."""


def greet_engineer(name: str, target_hours: int) -> str:
    """Return a motivational greeting message."""
    return f"Hello, {name}! Target for this year: {target_hours} hours."


def main() -> None:
    engineer_name = "Engineer"
    yearly_goal = 450
    message = greet_engineer(engineer_name, yearly_goal)
    print(message)


if __name__ == "__main__":
    main()