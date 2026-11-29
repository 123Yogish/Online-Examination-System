import time
import os
from playwright.sync_api import sync_playwright

os.makedirs('screenshots', exist_ok=True)

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(channel='chrome', headless=True)
        
        # 1. Capture Login
        context = browser.new_context(viewport={'width': 1280, 'height': 820})
        page = context.new_page()
        page.on('dialog', lambda d: d.accept())
        page.goto('http://127.0.0.1:3000/')
        page.wait_for_selector('text=ExamPulse')
        time.sleep(1)
        page.screenshot(path='screenshots/fig2_login.png')
        print('Saved fig2_login.png')

        # 2. Student Dashboard
        page.click('text=Student Demo')
        page.wait_for_selector('text=Student Assessment Portal')
        time.sleep(1.5)
        page.screenshot(path='screenshots/fig3_student_dashboard.png')
        print('Saved fig3_student_dashboard.png')

        # 3. Browse Exams Catalog
        page.click('text=Exams Catalog')
        page.wait_for_selector('text=Examinations Catalog')
        time.sleep(1)
        page.screenshot(path='screenshots/fig4_browse_exams.png')
        print('Saved fig4_browse_exams.png')

        # 4. Search Filter
        page.fill('input[placeholder*="Search exams"]', 'JavaScript')
        time.sleep(0.8)
        page.screenshot(path='screenshots/fig4b_search_exams.png')
        print('Saved fig4b_search_exams.png')
        context.close()

        # 5. Live Exam & Review with Fresh Student
        # Let's log in as student and take an exam
        context = browser.new_context(viewport={'width': 1280, 'height': 820})
        page = context.new_page()
        page.on('dialog', lambda d: d.accept())
        page.goto('http://127.0.0.1:3000/')
        page.click('text=Student Demo')
        page.wait_for_selector('text=Student Assessment Portal')
        time.sleep(1)

        # Click Start Exam on the first card
        page.locator('text=Start Examination').first.click()
        page.wait_for_selector('text=Question 1 of')
        time.sleep(1)
        page.screenshot(path='screenshots/fig5_live_exam.png')
        print('Saved fig5_live_exam.png')

        # Anti-cheating banner
        page.evaluate("""() => {
            Object.defineProperty(document, 'hidden', { value: true, writable: true });
            document.dispatchEvent(new Event('visibilitychange'));
        }""")
        time.sleep(0.8)
        page.screenshot(path='screenshots/fig6_integrity_alert.png')
        print('Saved fig6_integrity_alert.png')

        # Submit modal
        page.locator('header button:has-text("Submit Exam")').click()
        page.wait_for_selector('text=Confirm Exam Submission')
        time.sleep(0.6)
        page.screenshot(path='screenshots/fig7_submit_modal.png')
        print('Saved fig7_submit_modal.png')

        # Click confirm submission in modal
        page.locator('div[role="dialog"] button:has-text("Confirm Submission"), div.fixed button:has-text("Confirm Submission")').first.click()
        time.sleep(2)
        page.screenshot(path='screenshots/fig8_exam_review.png')
        print('Saved fig8_exam_review.png')

        # Return to Dashboard -> My Results
        page.click('text=Return to Dashboard')
        page.wait_for_selector('text=Student Assessment Portal')
        time.sleep(1)
        page.click('text=My Results')
        page.wait_for_selector('text=Your Examination History')
        time.sleep(1)
        page.screenshot(path='screenshots/fig9_student_history.png')
        print('Saved fig9_student_history.png')
        context.close()

        # 6. Teacher Flow
        context = browser.new_context(viewport={'width': 1280, 'height': 820})
        page = context.new_page()
        page.on('dialog', lambda d: d.accept())
        page.goto('http://127.0.0.1:3000/')
        page.click('text=Teacher Demo')
        page.wait_for_selector('text=Examiner & Faculty Management Center')
        time.sleep(1.5)
        page.screenshot(path='screenshots/fig10_teacher_dashboard.png')
        print('Saved fig10_teacher_dashboard.png')

        # Create Exam Editor
        page.click('text=Create New Examination')
        page.wait_for_selector('text=Author New Examination')
        time.sleep(1)
        page.screenshot(path='screenshots/fig11_exam_editor.png')
        print('Saved fig11_exam_editor.png')

        # Back to Dashboard and Submissions
        page.click('text=Back to Dashboard')
        page.wait_for_selector('text=Examiner & Faculty Management Center')
        time.sleep(1)
        page.locator('button:has-text("submissions")').first.click()
        page.wait_for_selector('text=Candidate Results')
        time.sleep(1)
        page.screenshot(path='screenshots/fig12_exam_submissions.png')
        print('Saved fig12_exam_submissions.png')
        context.close()

        browser.close()
        print('All screenshots complete!')

if __name__ == '__main__':
    run()
