from instagrapi import Client, exceptions
import tinydb
#for now supports only session id and not username and password
#this script role is to simply fetch the user data from instagram if needed(save it in a db)

class liveConnection:
    sessionid:str
    userId:int #from instagram
    clientObj:Client
    async def login(self,sessionId:str)->bool:
        """tries to login and fetch data from instagrapi then returns true if logged in else false"""
        # cl.set_settings(cl.load_settings("session.json")) might use later to save login details
        # cl.login(USERNAME, PASSWORD)
        # cl.dump_settings("session.json")

        if(not sessionId):
            return False
        self.clientObj = Client()
        try:
            print(1)
            await self.clientObj.login_by_sessionid(sessionId)
            print(2)
        except Exception as e:
            if (e is exceptions.ClientUnauthorizedError):
                print("wrong sessionid")
                return False
            else:
                print(e.with_traceback()) #unknown error
                return False
        print(3)
        self.userId = self.clientObj.user_block
        print(self.userId)
        return True
