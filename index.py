
import time
import threading
import sys
from textblob import TextBlob
from colorama import Fore, Style, init

# Initialize Colorama
init(autoreset=True)

# Sentiment counters
sentiment_counts = {
    "positive": 0,
    "negative": 0,
    "neutral": 0
}

# Conversation history
conversation_history = []


# 1. Loading Animation
def show_processing_animation():
    print(Fore.CYAN + "\nAnalyzing sentiment ", end="")

    for i in range(3):
        for symbol in ["|", "/", "-", "\\"]:
            print(Fore.YELLOW + symbol, end="\r")
            time.sleep(0.08)

    print(Fore.GREEN + "Analysis completed!       ")


# 2. Analyze Sentiment
def analyze_sentiment(text):

    blob = TextBlob(text)
    polarity = blob.sentiment.polarity

    if polarity > 0.1:
        sentiment = "positive"
        color = Fore.GREEN

    elif polarity < -0.1:
        sentiment = "negative"
        color = Fore.RED

    else:
        sentiment = "neutral"
        color = Fore.YELLOW

    # Determine sentiment strength
    strength_score = abs(polarity)

    if strength_score >= 0.6:
        strength = "Strong"
    elif strength_score >= 0.3:
        strength = "Moderate"
    else:
        strength = "Weak"

    sentiment_counts[sentiment] += 1

    conversation_history.append({
        "message": text,
        "sentiment": sentiment,
        "polarity": polarity
    })

    print(color + "\nSentiment: " + sentiment.upper())
    print(color + "Strength: " + strength)
    print(color + f"Polarity Score: {polarity:.2f}")

    return sentiment


# 3. Display Summary
def display_summary():

    total = sum(sentiment_counts.values())

    print(Fore.CYAN + "\n========== SENTIMENT SUMMARY ==========")

    print(Fore.GREEN + f"Positive Messages: {sentiment_counts['positive']}")
    print(Fore.RED + f"Negative Messages: {sentiment_counts['negative']}")
    print(Fore.YELLOW + f"Neutral Messages: {sentiment_counts['neutral']}")

    print(Fore.CYAN + f"Total Messages Analyzed: {total}")
    print(Fore.CYAN + "=======================================")


# 4. Execute Commands
def execute_command(command):

    command = command.lower().strip()

    if command == "summary":
        display_summary()

    elif command == "reset":

        sentiment_counts["positive"] = 0
        sentiment_counts["negative"] = 0
        sentiment_counts["neutral"] = 0

        conversation_history.clear()

        print(Fore.GREEN + "\nAll conversation data has been reset!")

    elif command == "history":

        print(Fore.CYAN + "\n========== CHAT HISTORY ==========")

        if not conversation_history:
            print("No conversation history available.")

        else:
            for i, item in enumerate(conversation_history, 1):
                print(f"\nMessage {i}: {item['message']}")
                print(f"Sentiment: {item['sentiment'].upper()}")
                print(f"Polarity: {item['polarity']:.2f}")

        print(Fore.CYAN + "==================================")

    elif command == "help":

        print(Fore.CYAN + "\nAvailable Commands:")
        print(Fore.GREEN + "summary  - Display sentiment summary")
        print(Fore.GREEN + "reset    - Reset all stored data")
        print(Fore.GREEN + "history  - Display previous messages")
        print(Fore.GREEN + "help     - Display available commands")
        print(Fore.GREEN + "exit     - End chatbot and save report")

    else:
        print(Fore.RED + "Unknown command! Type 'help' for assistance.")


# 5. Get Valid Username
def get_valid_name():

    while True:

        name = input(Fore.CYAN + "Please enter your name: ").strip()

        if name and all(part.isalpha() for part in name.split()):
            return name

        else:
            print(Fore.RED + "Invalid name! Please use alphabetic characters only.")


# 6. Save Final Report
def save_report(username):

    filename = username.replace(" ", "_") + "_sentiment_analysis.txt"

    total = sum(sentiment_counts.values())

    with open(filename, "w", encoding="utf-8") as file:

        file.write("SENTIMENT ANALYSIS FINAL REPORT\n")
        file.write("================================\n")

        file.write(f"Username: {username}\n")
        file.write(f"Total Messages: {total}\n\n")

        file.write(f"Positive Messages: {sentiment_counts['positive']}\n")
        file.write(f"Negative Messages: {sentiment_counts['negative']}\n")
        file.write(f"Neutral Messages: {sentiment_counts['neutral']}\n")

        file.write("\n========== MESSAGE HISTORY ==========\n")

        for i, item in enumerate(conversation_history, 1):

            file.write(f"\nMessage {i}: {item['message']}\n")
            file.write(f"Sentiment: {item['sentiment']}\n")
            file.write(f"Polarity: {item['polarity']:.2f}\n")

    print(Fore.GREEN + f"\nReport successfully saved as: {filename}")


# 7. Main Chatbot Loop
def main():

    print(Fore.CYAN + Style.BRIGHT + "\n======================================")
    print("       SENTIMENT ANALYSIS CHATBOT")
    print("======================================")

    print(Fore.GREEN + "\nWelcome to the Sentiment Analysis Chatbot!")

    username = get_valid_name()

    print(Fore.GREEN + f"\nHello {username}! Nice to meet you.")

    print(Fore.CYAN + "\nYou can:")
    print("- Type any sentence to analyze sentiment.")
    print("- Type 'summary' to view sentiment statistics.")
    print("- Type 'reset' to clear all stored data.")
    print("- Type 'history' to view previous messages.")
    print("- Type 'help' to see available commands.")
    print("- Type 'exit' to end the chatbot.")

    # Continuous chatbot loop
    while True:

        user_input = input(Fore.WHITE + "\nYou: ").strip()

        if not user_input:
            print(Fore.RED + "Please enter some text.")
            continue

        # Exit command
        if user_input.lower() == "exit":

            print(Fore.CYAN + "\nThank you for using the chatbot!")

            display_summary()
            save_report(username)

            print(Fore.GREEN + "\nGoodbye!")
            break

        # Handle chatbot commands
        elif user_input.lower() in [
            "summary", "reset", "history", "help"
        ]:

            execute_command(user_input)

        # Analyze normal user input
        else:

            show_processing_animation()

            analyze_sentiment(user_input)


# Run the chatbot
if __name__ == "__main__":
    main()
