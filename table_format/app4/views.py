from django.shortcuts import render

# Create your views here.


from django.http import HttpResponse

def cricket_table(request, cricketer_name, cricketer_role, cricketer_runs, cricketer_age):

    table_s = f'''
    <table border="1">
        <tr>
            <th>cricketer_name</th>
            <th>cricketer_role</th>
            <th>cricketer_runs</th>
            <th>cricketer_age</th>
        </tr>

        <tr>
            <td>{cricketer_name}</td>
            <td>{cricketer_role}</td>
            <td>{cricketer_runs}</td>
            <td>{cricketer_age}</td>
        </tr>
    </table>
    '''

    return HttpResponse(table_s)



from django.http import HttpResponse

def cricketer_data(request):

    cricket = [
        {'cricketer_name': 'virat kohli', 'cricketer_role': 'batsman', 'cricketer_runs': 28613, 'cricketer_age': 37},
        {'cricketer_name': 'rohit sharma', 'cricketer_role': 'batsman', 'cricketer_runs': 19000, 'cricketer_age': 38},
        {'cricketer_name': 'jasprit bumrah', 'cricketer_role': 'bowler', 'cricketer_runs': 500, 'cricketer_age': 32}
    ]

    table = f'''
    <h1 style=color:red>Cricket Records Table</h1>
    <table border=1 style="color:red">
        <tr>
            <th style="color:black">cricketer_name</th>
            <th style="color:red">cricketer_role</th>
            <th style="color:green">cricketer_runs</th>
            <th style="color:blue">cricketer_age</th>
        </tr>
    '''

    for i in cricket:
        table += f'''
        <tr>
            <td>{i['cricketer_name']}</td>
            <td>{i['cricketer_role']}</td>
            <td>{i['cricketer_runs']}</td>
            <td>{i['cricketer_age']}</td>
        </tr>
        '''

    table += '</table>'

    return HttpResponse(table)
