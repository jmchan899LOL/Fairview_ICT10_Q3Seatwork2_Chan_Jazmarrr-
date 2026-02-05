from pyscript import document

def checkTeam(event):
    registered = document.querySelector('input[name="registered"]:checked')
    medical = document.querySelector('input[name="medical"]:checked')
    grade = document.getElementById("grade").value
    section = document.getElementById("section").value
    output = document.getElementById("output")
    teamImage = document.getElementById("teamImage")

    # start with empty image
    teamImage.src = ""

    # check missing inputs, if there are any, it shows a message asking to answer all questions
    if registered is None or medical is None or grade == "" or section == "":
        output.innerText = "Please answer all questions."
    else:
       # check if the student is eligible to join the intramurals, if not, it gives intructions on how to be eligible
        if registered.value == "no":
            output.innerText = " Please register online to join the Intramurals by going to the school's official website and answering the form to participate."
        elif medical.value == "no":
            output.innerText = " Please secure a medical clearance by consulting a doctor."
        else:
            # Special students
            if grade == "11" and section == "Luna":
                team = "Yellow Tigers"
                image_url = "https://cdn.discordapp.com/attachments/829290676096729118/1468939500867686521/image.png?ex=6985d804&is=69848684&hm=17315f892cd3b36f602cbcc3661ec4834da766178ba878e881ff310e8d9fe335&"
            elif grade == "11" and section == "Amorsolo":
                team = "Green Hornets"
                image_url = "https://cdn.discordapp.com/attachments/829290676096729118/1468939576742514708/image.png?ex=6985d816&is=69848696&hm=7b9eed4e4d25213b7dfb695dc8cdc5944c273cd5e2766bdfab89461970b0ab1b&"
            elif grade == "12" and section == "Tino":
                team = "Red Bulldogs"
                image_url = "https://cdn.discordapp.com/attachments/829290676096729118/1468939545864310815/image.png?ex=6985d80f&is=6984868f&hm=82a7cb7022193a2a3bed4f0bd9165a3de37995ed8476b44039d00aae1b64c2c2&"
            elif grade == "12" and section == "Jose":
                team = "Blue Bears"
                image_url = "https://cdn.discordapp.com/attachments/829290676096729118/1468939606622867609/image.png?ex=6985d81d&is=6984869d&hm=6fc2dd05e70486428657257b5453e13167d47fc6ec1aec591356e1467930477f&"
            # Grades 7-10 normal section
            elif grade == "7":
                if section == "Ruby":
                    team = "Yellow Tigers"
                    image_url = "https://cdn.discordapp.com/attachments/829290676096729118/1468939500867686521/image.png?ex=6985d804&is=69848684&hm=17315f892cd3b36f602cbcc3661ec4834da766178ba878e881ff310e8d9fe335&"
                elif section == "Sapphire":
                    team = "Red Bulldogs"
                    image_url = "https://cdn.discordapp.com/attachments/829290676096729118/1468939545864310815/image.png?ex=6985d80f&is=6984868f&hm=82a7cb7022193a2a3bed4f0bd9165a3de37995ed8476b44039d00aae1b64c2c2&"
                elif section == "Emerald":
                    team = "Blue Bears"
                    image_url = "https://cdn.discordapp.com/attachments/829290676096729118/1468939606622867609/image.png?ex=6985d81d&is=6984869d&hm=6fc2dd05e70486428657257b5453e13167d47fc6ec1aec591356e1467930477f&"
                elif section == "Topaz":
                    team = "Green Hornets"
                    image_url = "https://cdn.discordapp.com/attachments/829290676096729118/1468939576742514708/image.png?ex=6985d816&is=69848696&hm=7b9eed4e4d25213b7dfb695dc8cdc5944c273cd5e2766bdfab89461970b0ab1b&"
            elif grade == "8":
                if section == "Ruby":
                    team = "Red Bulldogs"
                    image_url = "https://cdn.discordapp.com/attachments/829290676096729118/1468939545864310815/image.png?ex=6985d80f&is=6984868f&hm=82a7cb7022193a2a3bed4f0bd9165a3de37995ed8476b44039d00aae1b64c2c2&"
                elif section == "Sapphire":
                    team = "Green Hornets"
                    image_url = "https://cdn.discordapp.com/attachments/829290676096729118/1468939576742514708/image.png?ex=6985d816&is=69848696&hm=7b9eed4e4d25213b7dfb695dc8cdc5944c273cd5e2766bdfab89461970b0ab1b&"
                elif section == "Emerald":
                    team = "Yellow Tigers"
                    image_url = "https://cdn.discordapp.com/attachments/829290676096729118/1468939500867686521/image.png?ex=6985d804&is=69848684&hm=17315f892cd3b36f602cbcc3661ec4834da766178ba878e881ff310e8d9fe335&"
                elif section == "Topaz":
                    team = "Blue Bears"
                    image_url = "https://cdn.discordapp.com/attachments/829290676096729118/1468939606622867609/image.png?ex=6985d81d&is=6984869d&hm=6fc2dd05e70486428657257b5453e13167d47fc6ec1aec591356e1467930477f&"
            elif grade == "9":
                if section == "Ruby":
                    team = "Blue Bears"
                    image_url = "https://cdn.discordapp.com/attachments/829290676096729118/1468939606622867609/image.png?ex=6985d81d&is=6984869d&hm=6fc2dd05e70486428657257b5453e13167d47fc6ec1aec591356e1467930477f&"
                elif section == "Sapphire":
                    team = "Yellow Tigers"
                    image_url = "https://cdn.discordapp.com/attachments/829290676096729118/1468939500867686521/image.png?ex=6985d804&is=69848684&hm=17315f892cd3b36f602cbcc3661ec4834da766178ba878e881ff310e8d9fe335&"
                elif section == "Emerald":
                    team = "Green Hornets"
                    image_url = "https://cdn.discordapp.com/attachments/829290676096729118/1468939576742514708/image.png?ex=6985d816&is=69848696&hm=7b9eed4e4d25213b7dfb695dc8cdc5944c273cd5e2766bdfab89461970b0ab1b&"
                elif section == "Topaz":
                    team = "Red Bulldogs"
                    image_url = "https://cdn.discordapp.com/attachments/829290676096729118/1468939545864310815/image.png?ex=6985d80f&is=6984868f&hm=82a7cb7022193a2a3bed4f0bd9165a3de37995ed8476b44039d00aae1b64c2c2&"
            elif grade == "10":
                if section == "Ruby":
                    team = "Green Hornets"
                    image_url = "https://cdn.discordapp.com/attachments/829290676096729118/1468939576742514708/image.png?ex=6985d816&is=69848696&hm=7b9eed4e4d25213b7dfb695dc8cdc5944c273cd5e2766bdfab89461970b0ab1b&"
                elif section == "Sapphire":
                    team = "Yellow Tigers"
                    image_url = "https://cdn.discordapp.com/attachments/829290676096729118/1468939500867686521/image.png?ex=6985d804&is=69848684&hm=17315f892cd3b36f602cbcc3661ec4834da766178ba878e881ff310e8d9fe335&"
                elif section == "Emerald":
                    team = "Red Bulldogs"
                    image_url = "https://cdn.discordapp.com/attachments/829290676096729118/1468939545864310815/image.png?ex=6985d80f&is=6984868f&hm=82a7cb7022193a2a3bed4f0bd9165a3de37995ed8476b44039d00aae1b64c2c2&"
                elif section == "Topaz":
                    team = "Blue Bears"
                    image_url = "https://cdn.discordapp.com/attachments/829290676096729118/1468939606622867609/image.png?ex=6985d81d&is=6984869d&hm=6fc2dd05e70486428657257b5453e13167d47fc6ec1aec591356e1467930477f&"
            else:
                team = "Unknown Team"
                image_url = ""

            # show message and team mascot
            output.innerText = f"Congratulations! You are part of the {team} "
            teamImage.src = image_url
