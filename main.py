import asyncio
from PromptClaude import prompt_claude
from GatherImage import get_image_from_user

async def main():

    chat_history = []
    
    image_scanned = False

    while True:
        
        if not image_scanned:
            
            print("Please select an image you would like examined from your files\n")
            
            user_image = get_image_from_user()
            
            if not user_image:
                
                break
            
            await prompt_claude(chat_history=chat_history, image_byte_stream=user_image[0], extension_type=user_image[1])
            
            image_scanned = True
            
        else:
            user_input = input("\nDo you have any questions? (type 'exit' to exit): ")

            if user_input.lower() == "exit":
                break

            await prompt_claude(chat_history=chat_history, user_input=user_input)

asyncio.run(main())