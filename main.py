from flask import Flask, jsonify, request
from flask.json.provider import DefaultJSONProvider
from model.twit import Twit



twits = []

class CustomJSONProvider(DefaultJSONProvider):
    def default(self, obj):
        if isinstance(obj, Twit):
            return {'id': obj.id, 'body': obj.body, 'author': obj.author}
        return super().default(obj)


app = Flask(__name__)
app.json_provider_class = CustomJSONProvider
app.json = app.json_provider_class(app)

@app.route('/ping', methods=['GET'])
def ping():
    return jsonify({'response': 'API is on line'})
    

@app.route('/twit', methods=['POST'])
def create_twit():
    ''' {"body": "Hello World!", "author": "palaz"}
    '''
    twit_json = request.get_json()
    twit = Twit(twit_json['body'], twit_json['author'])
    twits.append(twit)
    return jsonify ({'status': 'success'})

@app.route('/twit', methods=['GET'])
def read_twits():
    return jsonify ({'twits': twits})

@app.route('/twit/<int:twit_id>', methods=['GET'])
def get_twit(twit_id):
    for twit in twits:
        if twit.id == twit_id:
            return jsonify(twit)
    return jsonify({'error': 'Twit not found'}), 404

@app.route('/twit/<int:twit_id>', methods=['PUT'])
def update_twit(twit_id):
    data = request.get_json()
    for twit in twits:
        if twit.id == twit_id:
            twit.body = data.get('body', twit.body)
            twit.author = data.get('author', twit.author)
            return jsonify({'status': 'updated'})
    return jsonify({'error': 'Twit not found'}), 404

@app.route('/twit/<int:twit_id>', methods=['DELETE'])
def delete_twit(twit_id):
    for i, twit in enumerate(twits):
        if twit.id == twit_id:
            del twits[i]
            return jsonify({'status': 'deleted'})
    return jsonify({'error': 'Twit not found'}), 404



if __name__ == '__main__':
    app.run(debug=True)
