from chalice import Blueprint, Response, BadRequestError
import json
import gzip

api = Blueprint(__name__)

@api.route('/')
def index():
    try:
        blob = json.dumps({'hello': 'world'}).encode('utf-8')
        compressed_blob = gzip.compress(blob)
        return Response(
            body=compressed_blob,
            status_code=200,
            headers={'Content-Type': 'application/json', 'Content-Encoding': 'gzip'}
        )
    except Exception as e:
        raise BadRequestError("An error occurred: {}".format(str(e)))

@api.route('/health', methods=['POST'])
def health_check():
    return Response(
        body=json.dumps({'status': 'healthy'}),
        status_code=200,
        headers={'Content-Type': 'application/json'}
    )
    