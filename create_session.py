"""
Session Creator for FallenMusic Bot
Generates a valid Pyrogram session string for the user account
"""

import asyncio
import os
from pathlib import Path
from dotenv import load_dotenv
from pyrogram import Client

load_dotenv()


async def create_session():
    """
    Create a new user session interactively
    """
    print("\n" + "="*50)
    print("  FallenMusic Bot - Session Creator")
    print("="*50 + "\n")

    # Get API credentials
    api_id = os.getenv("API_ID")
    api_hash = os.getenv("API_HASH")

    if not api_id or not api_hash:
        print("❌ Error: API_ID and API_HASH not found in environment variables!")
        print("\nPlease set them in your .env file:")
        print("  API_ID=your_api_id")
        print("  API_HASH=your_api_hash")
        return

    try:
        api_id = int(api_id)
    except ValueError:
        print("❌ Error: API_ID must be a number!")
        return

    print(f"✓ API_ID: {api_id}")
    print(f"✓ API_HASH: {api_hash[:10]}...\n")

    # Create a temporary client for session generation
    client = Client(
        "FallenAss_Temp",
        api_id=api_id,
        api_hash=api_hash,
        workdir=".",
    )

    try:
        print("📱 Starting authentication process...")
        print("(You will receive a code via Telegram)\n")

        # Start the client (this will prompt for phone number)
        await client.start()

        # Get the session string
        session_string = await client.export_session_string()

        print("\n✅ Session created successfully!\n")
        print("="*50)
        print("SESSION STRING:")
        print("="*50)
        print(session_string)
        print("="*50 + "\n")

        # Save to .env file
        save_choice = input("Do you want to save this to .env file? (y/n): ").strip().lower()

        if save_choice == 'y':
            env_path = Path(".env")

            # Read existing .env content
            env_content = ""
            if env_path.exists():
                with open(env_path, "r") as f:
                    env_content = f.read()

            # Update or add SESSION
            if "SESSION=" in env_content:
                # Replace existing SESSION
                lines = env_content.split("\n")
                new_lines = []
                for line in lines:
                    if line.startswith("SESSION="):
                        new_lines.append(f"SESSION={session_string}")
                    else:
                        new_lines.append(line)
                env_content = "\n".join(new_lines)
            else:
                # Add new SESSION
                env_content += f"\nSESSION={session_string}\n"

            with open(env_path, "w") as f:
                f.write(env_content)

            print("✅ Session saved to .env file!")

        # Clean up temporary session file
        temp_session = Path("FallenAss_Temp.session")
        if temp_session.exists():
            temp_session.unlink()

        print("\n📝 You can now run the bot with: python -m FallenMusic\n")

    except Exception as e:
        print(f"❌ Error during session creation: {e}")
        # Clean up on error
        temp_session = Path("FallenAss_Temp.session")
        if temp_session.exists():
            temp_session.unlink()
    finally:
        # Disconnect the client
        if client.is_connected:
            await client.stop()


if __name__ == "__main__":
    asyncio.run(create_session())
