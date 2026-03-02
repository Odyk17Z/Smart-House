#-*- coding:UTF-8 -*-
import asyncio, datetime, json

def checker():
    if """check sensor door""":
        return True
    else:
        return False

def log(reason, times):
    f = open("data/smart_house/logs.txt", "a")
    time = datetime.datetime.now()
    f.write(f'\n   {times}) -DOOR {str(reason)}!   {time.strftime("%a")} {time.strftime("%d")}-{time.strftime("%m")}-{time.strftime("%Y")} {time.strftime("%H")}-{time.strftime("%M")}-{time.strftime("%S")}')
    f.close()



async def main():
    while True:
        check = True
        if not check:
            await asyncio.sleep(1.9)

        else:
            with open('data/smart_house/logs.json', 'r') as f:
                logs = json.load(f)
        

            if """lights already ON""":
                pass
            else:
                """turn lights ON"""


            logs['times'] += 1
            log("OPENED", logs["times"])

            check = checker()
            while check != False:
                await asyncio.sleep(2.5)
                check = checker()


            if """lights already OFF""":
                pass
            else:
                """turn lights OFF"""


            logs['times'] += 1
            log("CLOSED", logs["times"])
            with open("data/smart_house/logs.json", "w") as f:
                json.dump(logs, f, indent=4)

            for i in range(15):
                check = checker()
                if check != False:
                    await asyncio.sleep(1.1)
                else:
                    break


   
asyncio.run(main())
