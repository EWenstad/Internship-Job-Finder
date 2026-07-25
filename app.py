from flask import Flask, request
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
    search_term = request.args.get('q','') 
    ret_str =  '''
    <style>
        body {
            background-color: rgb(33, 34, 34);
        }
        table {
            border-collapse: collapse;
        }

        table, th, td {
            border: 1px solid white;
            padding: 10px;
        }
        th {
            color: royalblue;
        }
        td, label {
            color: white;
        }
    </style> '''
    ret_str += f'''
    <form action="/" method="GET" class="search-form">
        <label for="search-site" class="visually-hidden"> Search a job: </label>
        <input type="search" id="site-search" name="q" placeholder="search..." value="{search_term}">
        <button type="submit"> Search </button>
    </form>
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
    sort = sorted(filtered, key=lambda job: job['company']) 
    for job in sort:
        if not search_term or search_term.lower() in job['title'].lower():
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