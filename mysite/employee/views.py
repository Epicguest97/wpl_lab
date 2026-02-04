from django.shortcuts import render
from datetime import datetime, date

def promotion_check(request):
    # Sample employee IDs for dropdown
    employee_ids = ['EMP001', 'EMP002', 'EMP003', 'EMP004', 'EMP005']
    
    result = None
    selected_employee = None
    joining_date = None
    years_of_experience = None
    
    if request.method == 'POST':
        selected_employee = request.POST.get('employee_id')
        joining_date_str = request.POST.get('joining_date')
        
        if joining_date_str:
            # Parse the date
            joining_date = datetime.strptime(joining_date_str, '%Y-%m-%d').date()
            today = date.today()
            
            # Calculate years of experience
            years_of_experience = (today - joining_date).days / 365.25
            
            # Check if eligible (more than 5 years)
            if years_of_experience > 5:
                result = 'YES'
            else:
                result = 'NO'
    
    return render(request, 'employee_form.html', {
        'employee_ids': employee_ids,
        'result': result,
        'selected_employee': selected_employee,
        'joining_date': joining_date,
        'years_of_experience': round(years_of_experience, 2) if years_of_experience else None
    })
