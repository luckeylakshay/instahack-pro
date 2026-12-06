from flask import Flask, render_template, request, jsonify
import instaloader
import os
import time
import random

app = Flask(__name__)

def get_instagram_data(username):
    L = instaloader.Instaloader()
    try:
        profile = instaloader.Profile.from_username(L.context, username)
        
        # Safely extract data with fallbacks for restricted fields
        data = {
            'username': profile.username,
            'full_name': profile.full_name or '',
            'biography': profile.biography or '',
            'followers': profile.followers,
            'followees': profile.followees,
            'posts_count': profile.mediacount,
            'profile_pic_url': profile.profile_pic_url,
            'is_private': profile.is_private,
            'recent_posts': []
        }
        
        # Get last 6 posts safely
        try:
            for i, post in enumerate(profile.get_posts()):
                if i >= 6:
                    break
                data['recent_posts'].append({
                    'url': post.url,
                    'caption': post.caption[:100] if post.caption else '',
                    'likes': post.likes,
                    'comments': post.comments,
                    'date': str(post.date_local)
                })
        except Exception:
            pass  # If posts fail, continue without them
        
        return data
        
    except Exception as e:
        return {'error': str(e)}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/hack', methods=['POST'])
def hack():
    username = request.json.get('username', '').strip()
    if not username:
        return jsonify({'error': 'Username required'}), 400
    
    # Simulate processing delay for drama
    time.sleep(random.uniform(2, 4))
    
    data = get_instagram_data(username)
    return jsonify(data)

@app.route('/unlock', methods=['POST'])
def unlock():
    return jsonify({
        'status': 'processing',
        'message': 'Payment verified. Initiating deep access protocol...',
        'eta': '15-20 minutes'
    })

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)