from flask import Flask, Blueprint, request, render_template
from flask import jsonify, redirect, make_response, url_for
import os
import json
import pymysql
import logging
from logging.config import dictConfig
from flask_wtf import FlaskForm 
from wtforms import StringField, PasswordField ,SubmitField 
from wtforms.validators import InputRequired, Length

dictConfig({ #서버에 무슨일이 생기면 기록을 남길건데, 어떻게 남길지
    'version': 1,
    'formatters': { #[날짜] 등급이름 : 메시지 식으로 나옴
        'default': {
            'format': '[%(asctime)s] %(levelname)s in %(module)s: %(message)s',
        }
    },
    'handlers': { #에러가 나면 터미널창에 보여줘라 
        'wsgi': {
            'class': 'logging.StreamHandler',
            'stream': 'ext://flask.logging.wsgi_errors_stream',
            'formatter': 'default'
        },
        'file': { #터미널뿐만 아니라 flask_server.log형식으로 파일로도 저장해줘라
            'class': 'logging.FileHandler',
            'filename': 'flask_server.log',
            'formatter': 'default',
            'level': 'INFO',
            'encoding': 'utf-8'
        }
    },
    'root': {
        'level': 'INFO', #너무 사소한건 무시, 중요한정보"INFO"이상의 로그만 기록하겠다 등급설정
        'handlers': ['wsgi', 'file']
    }
})


app = Flask(__name__) #flask서버 인스턴스 #__name__이 의미 : 현재 file 의미
app.config['SECRET_KEY'] = 'my_mart_project_2026_!@#' #우리끼리만 아는 보안키
app.config['JSON_AS_ASCII'] = False
app.config['MYSQL_HOST'] = '34.170.144.32'
app.config['MYSQL_USER'] = 'hohomart'
app.config['MYSQL_PORT'] = 3306
app.config['MYSQL_PASSWORD'] ='12341234'
app.config['MYSQL_DB'] = 'hohomart'

###############################⬆️일반설정 완료⬆️###############################


def getConnection():
    return pymysql.connect(
        host = app.config['MYSQL_HOST'],
        port = app.config['MYSQL_PORT'],
        user = app.config['MYSQL_USER'],
        password = app.config['MYSQL_PASSWORD'],
        db = app.config['MYSQL_DB']
    )

#라우팅
@app.route("/")
def index():
    app.logger.info('%s logged in successfully', '성공')
    app.logger.info(f'[{request.method}] {request.path}')
    return render_template('index.html')

#상품목록 조회
@app.route('/view_products')
def view_products():
    try :
        conn = getConnection()
        cur = conn.cursor()
        # 단순 리스트업
        sql = "SELECT * FROM prod_info"
        cur.execute(sql)
        data = cur.fetchall()

        conn.close()

        return render_template('mart.html', products = data)

    except Exception as e:
        app.logger.error(f'조회 중 에러 발생 :{str(e)}')
        return 'DB연결 상태를 확인해주세요!'

#상품목록 





















# flask 서버 가동
if __name__ == '__main__': 
    app.run('0.0.0.0', port=5000, debug=True, use_reloader=True) 
    #debug면 에러가 나면 브라우저에 설명을 달아라 (개발할때 필요), 
    #use_reloader(소스가 변경되면 자동으로 실행시켜라)