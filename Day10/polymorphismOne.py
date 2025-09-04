class VideoPlayer:
    def play(self):
        print("Playing video")

class MP4(VideoPlayer):
    def play(self):
        print("Playing MP4 video")

if __name__== '__main__':
    plays = [VideoPlayer(), MP4(), MP4(), VideoPlayer(), VideoPlayer(), MP4()]
    for obj in plays:
        obj.play()