def analyze_job(job_text):
    text = job_text.lower()
    reasons = []
    fake_score = 0

    money_words = ['registration fee', 'pay fee', 'deposit',
                   'send money', 'processing fee', 'training fee']
    for word in money_words:
        if word in text:
            fake_score += 30  
            reasons.append("Asks for money or registration fee")
            break  

    document_words = ['aadhar', 'aadhaar', 'pan card', 'passport copy',
                      'bank account details', 'bank details']
    for word in document_words:
        if word in text:
            fake_score += 25
            reasons.append("Asks for personal documents like Aadhar or PAN")
            break

    if any(w in text for w in ['no experience needed', 'no experience required',
                                'freshers only', 'no qualification']):
        if any(w in text for w in ['50000', '60000', '70000', '80000',
                                    '1 lakh', '1lakh']):
            fake_score += 25
            reasons.append("Very high salary promised with no experience required")

    urgency_words = ['urgent hiring', 'immediate joining', 'apply now limited seats',
                     'last 2 hours', 'only today', 'guaranteed job']
    for word in urgency_words:
        if word in text:
            fake_score += 15
            reasons.append("Creates fake urgency to pressure you")
            break
    company_words = ['pvt ltd', 'private limited', 'inc', 'technologies',
                     'solutions', 'services', 'company']
    has_company = any(word in text for word in company_words)
    if not has_company:
        fake_score += 15
        reasons.append("No company name mentioned")
    if any(w in text for w in ['@gmail.com', '@yahoo.com', '@rediffmail.com']):
        fake_score += 10
        reasons.append("Uses personal email like Gmail instead of company email")

    if 'work from home' in text and any(
        w in text for w in ['40000', '50000', '60000', '1 lakh']):
        fake_score += 15
        reasons.append("Work from home with unrealistically high salary")
    if fake_score >= 40:
        result = "FAKE"
    elif fake_score >= 20:
        result = "SUSPICIOUS"
    else:
        result = "REAL"
    confidence_score = min(fake_score, 100)
    if not reasons:
        reasons.append("No major red flags found")
    return {
        'result': result,
        'confidence_score': confidence_score,
        'reasons': ', '.join(reasons) 
    }
