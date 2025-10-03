from model.user import User

class Twit:
    _id_counter = 1

    def __init__(self, body, author):
        self.id = Twit._id_counter
        Twit._id_counter += 1
        self.body = body
        self.author = author