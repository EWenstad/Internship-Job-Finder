from flask import Flask
import sqlite3
import Fetch

app = Flask(__name__)

@app.route('/')
def homepage():
    connection = sqlite3.connect('jobs.db')
    cursor = connection.cursor()
    cursor.execute('SELECT * FROM jobs')
    rows = cursor.fetchall()
    connection.close()
    ret_str =  '''
    <table> 
        <tr>
            <th>Title</th> 
            <th>Company</th>
            <th>Location</th>
            <th>Commitment</th>
            <th>Link</th>
        </tr>
        '''
    job_dict = []
    for row in rows:
        d = {}
        d['title'] = row[1]
        d['location'] = row[2]
        d['commitment'] = row[3]
        d['url'] = row[4]
        d['company'] = row[6]
        job_dict.append(d)

    filtered = Fetch.listings(job_dict)
    for job in filtered:
        ret_str += f'''
        <tr>
                <td>{job['title']}</td>
                <td>{job['company']}</td>
                <td>{job['location']}</td>
                <td>{job['commitment']}</td>
                <td><a href="{job['url']}">{job['url']}</a></td>
        </tr>   
    '''
    ret_str += '''</table>'''
    return ret_str



if __name__ == '__main__':
    app.run(debug=True)