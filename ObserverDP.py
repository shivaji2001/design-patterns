# Here we will build observer design pattern for youtube, as in youtube there is a channel and there are many sybscribers so subscribers gets notfied whenever new video is uploaded on the subscribed channel so we will use observer design pattern in this.
from abc import abstractmethod 
class IChannel:
    @abstractmethod
    def subscribe(subscriber):
        pass
    @abstractmethod
    def unsubscribe(subscriber):
        pass
    @abstractmethod
    def notify():
        pass
class ISubscriber:
    @abstractmethod
    def update():
        pass
class Channel(IChannel):
    def __init__(self,name):
        self.subscribers=[]
        self.name=name
        self.latestvideo=""
    def subscribe(self,subscriber):
        self.subscribers.append(subscriber)
    def unsubscribe(self,subscriber):
        self.subscribers.remove(subscriber)
    def notify(self):
        for subscriber in self.subscribers:
            subscriber.update()
    def uploadVideo(self,title):
        self.latestvideo=title
    def getVideoData(self):
        return f"Watch Latest video is of channel:{self.name} and the video is {self.latestvideo}."

class Subscriber(ISubscriber):
    def __init__(self,name,channel):
        self.name=name
        self.channel=channel
    def update(self):
        print(f"Hello {self.name} kindly watch ",self.channel.getVideoData())

if __name__ == '__main__':
    channel1=Channel("CodeWithHarry")
    subscriber1=Subscriber("Shivanshu",channel1)
    subscriber2=Subscriber("Deepak",channel1)
    channel1.uploadVideo("Learn Design Patterns")
    channel1.subscribe(subscriber1)
    channel1.subscribe(subscriber2)
    channel1.notify()

    channel1.unsubscribe(subscriber1)
    channel1.notify()

        


    

        
    



