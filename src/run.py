from key_gen import make_keys
from encrypt import encrypt
from decrypt import decrypt_most_recent
import emoji

if __name__ == "__main__":
    print("Running")

    encrypt("santiy check: hello world 🏠")
    result = decrypt_most_recent()
    print(f"result={result}\n\n\n")
    
    while True:
        print("You are in command mode. To enter chat mode enter 'chat'. To generate keys enter 'keygen'. To quit enter 'quit'")
        cmd = input("cmd: ")
        if cmd == "chat":
            print("You are in chat mode. Enter any message. Enter '~q' to exit chat mode.")
            while True:
                msg = input("you: ")
                if msg == "~q":
                    break

                encrypt(msg)

                # simulate chat
                new_msg = decrypt_most_recent()
                print(f"echo: {new_msg}")
        if cmd == "keygen":
            print("Generating new keys. Please wait a moment...")
            make_keys()
            print("Keys successfully generated.")