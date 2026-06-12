"""
generate_corpus.py -- Generates ~30 synthetic HR / employee-handbook policy documents
as Markdown files with YAML frontmatter. Uses only Python standard library.

Usage:
    python generate_corpus.py

Output:
    ../data/policies/POL-XXX-title-slug.md  (relative to this script)
"""

import os
import random
import textwrap
from datetime import date, timedelta

random.seed(42)

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.normpath(os.path.join(SCRIPT_DIR, "..", "data", "policies"))

# ---------------------------------------------------------------------------
# Reference data
# ---------------------------------------------------------------------------

DOC_TYPES = [
    "Workplace Conduct",
    "Benefits and Leave",
    "Operations and Safety",
    "Employment Terms",
    "Data and Privacy",
    "HR Compliance",
]

DEPARTMENTS = [
    "Human Resources",
    "Legal and Compliance",
    "Operations",
    "IT and Security",
    "Executive Leadership",
]

APPLIES_TO = ["All Employees", "Full-Time Employees", "All Staff and Contractors"]

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _days(lo=5, hi=90):
    return "{} business days".format(random.randint(lo, hi))


def _percent(lo=1, hi=25):
    return "{}%".format(round(random.uniform(lo, hi), 1))


def _hours(lo=1, hi=48):
    return "{} hours".format(random.randint(lo, hi))


def _clause(major, minor=None, sub=None):
    parts = [str(major)]
    if minor is not None:
        parts.append(str(minor))
    if sub is not None:
        parts.append(str(sub))
    return ".".join(parts)


# ---------------------------------------------------------------------------
# Section-content generators (each returns list of (heading, paragraphs))
# ---------------------------------------------------------------------------


def _code_of_conduct():
    return [
        (
            "1. Purpose and Scope",
            [
                "This policy establishes the standards of professional conduct expected "
                "of all employees, contractors, and temporary staff. It applies to all "
                "workplace interactions, whether in-person, remote, or at company-sponsored events.",
                "The Company is committed to maintaining a respectful, ethical, and productive "
                "work environment. All employees are expected to uphold the values outlined "
                "in this policy at all times during the course of their employment.",
            ],
        ),
        (
            "2. Professional Behaviour",
            [
                "{c} Employees must treat all colleagues, clients, and business partners "
                "with dignity, respect, and fairness regardless of position or tenure.".format(
                    c=_clause(2, 1)
                ),
                "{c} Employees must not engage in any activity that creates a conflict of "
                "interest with their duties. Any potential conflicts must be disclosed to "
                "their manager and Human Resources within {d} of becoming aware.".format(
                    c=_clause(2, 2), d=_days(3, 10)
                ),
                "{c} Company resources, including equipment, software, and supplies, must "
                "be used solely for legitimate business purposes unless prior approval is "
                "obtained from the employee's direct manager.".format(c=_clause(2, 3)),
            ],
        ),
        (
            "3. Confidentiality",
            [
                "{c} Employees must protect proprietary information, trade secrets, and "
                "confidential business data. Disclosure of confidential information to "
                "unauthorized parties is grounds for immediate disciplinary action.".format(
                    c=_clause(3, 1)
                ),
                "{c} Confidentiality obligations continue after separation from the Company "
                "for a minimum period of 24 months.".format(c=_clause(3, 2)),
            ],
        ),
        (
            "4. Compliance with Laws",
            [
                "{c} All employees must comply with applicable federal, state, and local "
                "laws and regulations in the performance of their duties.".format(
                    c=_clause(4, 1)
                ),
                "{c} Any known or suspected violations of law must be reported to the "
                "Legal and Compliance department within {d}.".format(
                    c=_clause(4, 2), d=_days(1, 3)
                ),
            ],
        ),
        (
            "5. Violations and Consequences",
            [
                "{c} Violations of this policy may result in disciplinary action up to and "
                "including termination of employment, depending on the severity of the "
                "violation.".format(c=_clause(5, 1)),
                "{c} Employees who witness violations are encouraged to report them through "
                "the appropriate channels without fear of retaliation.".format(c=_clause(5, 2)),
            ],
        ),
    ]


def _anti_harassment():
    return [
        (
            "1. Policy Statement",
            [
                "The Company is committed to providing a workplace free from harassment, "
                "discrimination, and retaliation. This policy applies to all employees, "
                "applicants, contractors, interns, and visitors.",
                "Harassment based on race, color, religion, sex, national origin, age, "
                "disability, genetic information, sexual orientation, gender identity, or "
                "any other protected characteristic is strictly prohibited.",
            ],
        ),
        (
            "2. Definitions",
            [
                "{c} Harassment includes unwelcome conduct that is based on a protected "
                "characteristic and that creates an intimidating, hostile, or offensive "
                "work environment.".format(c=_clause(2, 1)),
                "{c} Sexual harassment includes unwelcome sexual advances, requests for "
                "sexual favors, and other verbal, physical, or visual conduct of a sexual "
                "nature.".format(c=_clause(2, 2)),
                "{c} Retaliation means any adverse action taken against an individual for "
                "reporting harassment, participating in an investigation, or opposing "
                "discriminatory practices.".format(c=_clause(2, 3)),
            ],
        ),
        (
            "3. Reporting Procedures",
            [
                "{c} Employees who experience or witness harassment must report it to their "
                "manager, Human Resources, or through the anonymous ethics hotline within "
                "{d} of the incident.".format(c=_clause(3, 1), d=_days(3, 10)),
                "{c} Managers who receive a harassment complaint must forward it to Human "
                "Resources within {d}.".format(c=_clause(3, 2), d=_days(1, 2)),
            ],
        ),
        (
            "4. Investigation Process",
            [
                "{c} All complaints will be investigated promptly, thoroughly, and "
                "impartially. Investigations must commence within {d} of the complaint "
                "being received by Human Resources.".format(
                    c=_clause(4, 1), d=_days(2, 5)
                ),
                "{c} The investigation must be completed within {d} unless circumstances "
                "require an extension, which must be approved by the VP of Human Resources.".format(
                    c=_clause(4, 2), d=_days(20, 45)
                ),
                "{c} Both the complainant and the respondent will be informed of the "
                "outcome within {d} of the investigation's conclusion.".format(
                    c=_clause(4, 3), d=_days(3, 5)
                ),
            ],
        ),
    ]


def _pto_policy():
    return [
        (
            "1. Purpose",
            [
                "This policy establishes the guidelines for Paid Time Off (PTO) accrual, "
                "usage, and carryover for all eligible employees. PTO encompasses vacation "
                "days, personal days, and sick leave under a unified bank.",
            ],
        ),
        (
            "2. Eligibility and Accrual",
            [
                "{c} Full-time employees begin accruing PTO on their first day of employment. "
                "Part-time employees working 20 or more hours per week accrue PTO on a "
                "pro-rata basis.".format(c=_clause(2, 1)),
                "{c} Accrual rates are as follows: 0-2 years of service: 15 days per year; "
                "3-5 years: 20 days per year; 6-10 years: 25 days per year; 10+ years: "
                "30 days per year.".format(c=_clause(2, 2)),
                "{c} The maximum PTO accrual cap is 1.5 times the annual accrual rate. "
                "Once the cap is reached, accrual stops until PTO is used.".format(
                    c=_clause(2, 3)
                ),
            ],
        ),
        (
            "3. Requesting Time Off",
            [
                "{c} PTO requests must be submitted through the HR management system at "
                "least {d} in advance for planned absences.".format(
                    c=_clause(3, 1), d=_days(5, 14)
                ),
                "{c} Requests of 5 or more consecutive days require manager approval and "
                "must be submitted at least {d} in advance.".format(
                    c=_clause(3, 2), d=_days(14, 30)
                ),
                "{c} Unplanned absences (e.g., illness) must be reported to the employee's "
                "manager before the start of the scheduled workday.".format(c=_clause(3, 3)),
            ],
        ),
        (
            "4. Carryover and Payout",
            [
                "{c} Employees may carry over up to 5 unused PTO days into the following "
                "calendar year. Carryover days must be used by March 31.".format(
                    c=_clause(4, 1)
                ),
                "{c} Upon separation, employees will be paid out for accrued but unused PTO "
                "up to the maximum carryover amount, subject to applicable tax withholding.".format(
                    c=_clause(4, 2)
                ),
            ],
        ),
    ]


def _family_medical_leave():
    return [
        (
            "1. Overview",
            [
                "This policy provides guidelines for family and medical leave in compliance "
                "with applicable federal and state laws. It covers parental leave, medical "
                "leave for serious health conditions, and family caregiving leave.",
            ],
        ),
        (
            "2. Eligibility",
            [
                "{c} Employees who have completed at least 12 months of continuous service "
                "and worked at least 1,250 hours in the preceding 12 months are eligible "
                "for family and medical leave.".format(c=_clause(2, 1)),
                "{c} Eligible employees may take up to 12 weeks of unpaid, job-protected "
                "leave in a 12-month period.".format(c=_clause(2, 2)),
            ],
        ),
        (
            "3. Qualifying Reasons",
            [
                "{c} Birth, adoption, or foster placement of a child.".format(c=_clause(3, 1)),
                "{c} A serious health condition that renders the employee unable to perform "
                "the essential functions of their position.".format(c=_clause(3, 2)),
                "{c} Care for a spouse, child, or parent with a serious health condition.".format(
                    c=_clause(3, 3)
                ),
                "{c} Qualifying exigency arising from a family member's active military "
                "duty or call to active duty.".format(c=_clause(3, 4)),
            ],
        ),
        (
            "4. Notification and Documentation",
            [
                "{c} Employees must provide at least {d} notice for foreseeable leave. "
                "For unforeseeable leave, notice must be given as soon as practicable.".format(
                    c=_clause(4, 1), d=_days(20, 30)
                ),
                "{c} Medical certification from a healthcare provider must be submitted "
                "within {d} of the leave request.".format(
                    c=_clause(4, 2), d=_days(10, 15)
                ),
            ],
        ),
        (
            "5. Return to Work",
            [
                "{c} Employees returning from medical leave must provide a fitness-for-duty "
                "certification before resuming work.".format(c=_clause(5, 1)),
                "{c} Employees will be restored to their original position or an equivalent "
                "position with equivalent pay, benefits, and working conditions.".format(
                    c=_clause(5, 2)
                ),
            ],
        ),
    ]


def _employee_benefits():
    return [
        (
            "1. Scope",
            [
                "This document outlines the benefits available to eligible employees, "
                "including health insurance, dental and vision coverage, life insurance, "
                "disability coverage, and supplemental benefits.",
            ],
        ),
        (
            "2. Health Insurance",
            [
                "{c} Full-time employees are eligible for health insurance coverage "
                "beginning on the first day of the month following 30 days of employment.".format(
                    c=_clause(2, 1)
                ),
                "{c} The Company contributes {p} of the premium cost for employee-only "
                "coverage. Dependent coverage is available with the employee paying the "
                "difference in premium.".format(c=_clause(2, 2), p=_percent(70, 85)),
                "{c} Open enrollment occurs annually in November. Changes outside of open "
                "enrollment are permitted only for qualifying life events.".format(
                    c=_clause(2, 3)
                ),
            ],
        ),
        (
            "3. Life and Disability Insurance",
            [
                "{c} The Company provides basic life insurance equal to one times the "
                "employee's annual salary, up to a maximum of $500,000.".format(
                    c=_clause(3, 1)
                ),
                "{c} Short-term disability provides {p} of base salary for up to 26 weeks. "
                "Long-term disability provides {p2} of base salary after the short-term "
                "period expires.".format(
                    c=_clause(3, 2), p=_percent(60, 70), p2=_percent(50, 60)
                ),
            ],
        ),
        (
            "4. Employee Assistance Program",
            [
                "{c} All employees and their household members have access to the Employee "
                "Assistance Program (EAP), which provides confidential counseling, legal "
                "consultation, and financial planning services at no cost.".format(
                    c=_clause(4, 1)
                ),
                "{c} EAP services include up to 6 counseling sessions per issue per year.".format(
                    c=_clause(4, 2)
                ),
            ],
        ),
    ]


def _workplace_safety():
    return [
        (
            "1. Purpose and Scope",
            [
                "This policy establishes requirements for maintaining a safe and healthy "
                "workplace for all employees, contractors, and visitors. It complies with "
                "applicable occupational safety and health regulations.",
            ],
        ),
        (
            "2. Responsibilities",
            [
                "{c} Management is responsible for identifying and eliminating workplace "
                "hazards, providing appropriate safety equipment, and ensuring all employees "
                "receive required safety training.".format(c=_clause(2, 1)),
                "{c} Employees are responsible for following all safety procedures, using "
                "required protective equipment, and reporting unsafe conditions to their "
                "supervisor within {d}.".format(c=_clause(2, 2), d=_days(1, 2)),
            ],
        ),
        (
            "3. Incident Reporting",
            [
                "{c} All workplace injuries, illnesses, and near-miss incidents must be "
                "reported to the employee's supervisor and the Safety Officer within "
                "{h} of occurrence.".format(c=_clause(3, 1), h=_hours(4, 24)),
                "{c} A written incident report must be completed within {d} using the "
                "standard Incident Report Form.".format(c=_clause(3, 2), d=_days(1, 3)),
                "{c} Serious incidents requiring medical treatment beyond first aid must "
                "be reported to the Operations department immediately.".format(c=_clause(3, 3)),
            ],
        ),
        (
            "4. Safety Training",
            [
                "{c} All new employees must complete general safety orientation within "
                "{d} of their start date.".format(c=_clause(4, 1), d=_days(3, 10)),
                "{c} Role-specific safety training must be completed before employees "
                "begin performing tasks associated with identified hazards.".format(
                    c=_clause(4, 2)
                ),
                "{c} Refresher training must be completed annually for all employees in "
                "roles with identified safety risks.".format(c=_clause(4, 3)),
            ],
        ),
        (
            "5. Emergency Procedures",
            [
                "{c} Emergency evacuation drills must be conducted at least twice per year "
                "at each company facility.".format(c=_clause(5, 1)),
                "{c} All employees must know the location of emergency exits, fire "
                "extinguishers, and first aid kits in their work area.".format(c=_clause(5, 2)),
            ],
        ),
    ]


def _remote_work():
    return [
        (
            "1. Purpose",
            [
                "This policy establishes the guidelines and expectations for employees "
                "who work remotely, whether on a full-time, part-time, or occasional basis. "
                "It ensures consistency and accountability across remote work arrangements.",
            ],
        ),
        (
            "2. Eligibility",
            [
                "{c} Remote work eligibility is determined by the employee's manager in "
                "consultation with Human Resources, based on job function, performance "
                "history, and business needs.".format(c=_clause(2, 1)),
                "{c} Employees must have completed at least 90 days of employment before "
                "requesting a remote work arrangement.".format(c=_clause(2, 2)),
                "{c} Remote work arrangements must be documented using the Remote Work "
                "Agreement form and approved by the department head.".format(c=_clause(2, 3)),
            ],
        ),
        (
            "3. Workspace Requirements",
            [
                "{c} Remote employees must maintain a dedicated workspace that meets "
                "ergonomic and safety standards as outlined in the Workplace Safety Policy.".format(
                    c=_clause(3, 1)
                ),
                "{c} The Company will provide a one-time home office stipend of $500 for "
                "approved full-time remote employees. Equipment must meet IT security "
                "requirements.".format(c=_clause(3, 2)),
            ],
        ),
        (
            "4. Work Hours and Availability",
            [
                "{c} Remote employees must be available during core business hours of "
                "9:00 AM to 3:00 PM in their local time zone.".format(c=_clause(4, 1)),
                "{c} Overtime for non-exempt remote employees must be pre-approved by "
                "their manager in accordance with the Compensation Policy.".format(
                    c=_clause(4, 2)
                ),
            ],
        ),
        (
            "5. Data Security",
            [
                "{c} Remote employees must follow all requirements of the Data Protection "
                "and IT Acceptable Use policies when working outside company premises.".format(
                    c=_clause(5, 1)
                ),
                "{c} Company data must not be stored on personal devices unless approved "
                "by the IT and Security department.".format(c=_clause(5, 2)),
            ],
        ),
    ]


def _compensation():
    return [
        (
            "1. Purpose",
            [
                "This policy outlines the Company's approach to employee compensation, "
                "including base salary, salary adjustments, pay grades, and pay equity. "
                "It applies to all regular full-time and part-time employees.",
            ],
        ),
        (
            "2. Pay Structure",
            [
                "{c} The Company maintains a structured pay grade system with defined "
                "salary ranges for each grade. Each position is assigned to a pay grade "
                "based on job evaluation and market data.".format(c=_clause(2, 1)),
                "{c} Starting salaries are determined based on the candidate's experience, "
                "qualifications, and the position's pay range. Starting salary must fall "
                "within the first quartile of the assigned pay grade unless an exception "
                "is approved by the VP of Human Resources.".format(c=_clause(2, 2)),
            ],
        ),
        (
            "3. Salary Reviews",
            [
                "{c} Annual salary reviews are conducted in conjunction with the performance "
                "review cycle. Merit increases are based on individual performance ratings "
                "and available budget.".format(c=_clause(3, 1)),
                "{c} Market adjustments may be made outside the annual cycle when data "
                "indicates a position's compensation is below {p} of the market median.".format(
                    c=_clause(3, 2), p=_percent(80, 90)
                ),
            ],
        ),
        (
            "4. Overtime",
            [
                "{c} Non-exempt employees are entitled to overtime pay at 1.5 times their "
                "regular hourly rate for hours worked in excess of 40 hours per workweek.".format(
                    c=_clause(4, 1)
                ),
                "{c} All overtime must be pre-approved by the employee's direct supervisor. "
                "Unauthorized overtime may result in disciplinary action.".format(
                    c=_clause(4, 2)
                ),
            ],
        ),
    ]


def _onboarding():
    return [
        (
            "1. Introduction",
            [
                "This procedure details the steps for onboarding new employees from "
                "offer acceptance through the end of their probationary period. All "
                "departments must follow these procedures to ensure a consistent and "
                "compliant onboarding experience.",
            ],
        ),
        (
            "2. Pre-Start Requirements",
            [
                "{c} The hiring manager must submit the New Hire Request form to Human "
                "Resources at least {d} before the employee's start date.".format(
                    c=_clause(2, 1), d=_days(10, 15)
                ),
                "{c} Background checks, including employment verification and criminal "
                "history screening, must be completed and cleared before the employee's "
                "first day.".format(c=_clause(2, 2)),
                "{c} IT must provision all required equipment, accounts, and access "
                "credentials at least {d} before the start date.".format(
                    c=_clause(2, 3), d=_days(2, 5)
                ),
            ],
        ),
        (
            "3. First Day Orientation",
            [
                "{c} New employees must attend an orientation session conducted by Human "
                "Resources, covering company history, values, organizational structure, "
                "and key policies.".format(c=_clause(3, 1)),
                "{c} The following documents must be completed on the first day: tax "
                "withholding forms, benefits enrollment forms, emergency contact information, "
                "employee handbook acknowledgment, and confidentiality agreement.".format(
                    c=_clause(3, 2)
                ),
            ],
        ),
        (
            "4. Probationary Period",
            [
                "{c} All new employees are subject to a 90-day probationary period. During "
                "this period, the employee's manager must conduct check-in meetings at "
                "30, 60, and 90 days.".format(c=_clause(4, 1)),
                "{c} A formal evaluation must be completed at the end of the probationary "
                "period to confirm continued employment.".format(c=_clause(4, 2)),
            ],
        ),
    ]


def _performance_management():
    return [
        (
            "1. Framework Overview",
            [
                "This framework establishes the Company's approach to performance management, "
                "including goal setting, ongoing feedback, formal reviews, and performance "
                "improvement plans. It applies to all regular employees.",
            ],
        ),
        (
            "2. Goal Setting",
            [
                "{c} All employees must have documented performance goals established "
                "within {d} of the start of each fiscal year or within {d2} of their "
                "hire date.".format(
                    c=_clause(2, 1), d=_days(20, 30), d2=_days(30, 45)
                ),
                "{c} Goals must be specific, measurable, achievable, relevant, and "
                "time-bound (SMART). Each employee should have 3 to 5 goals.".format(
                    c=_clause(2, 2)
                ),
            ],
        ),
        (
            "3. Performance Reviews",
            [
                "{c} Formal performance reviews are conducted annually. Mid-year check-ins "
                "are encouraged but not mandatory.".format(c=_clause(3, 1)),
                "{c} Performance is rated on a 5-point scale: Exceptional, Exceeds "
                "Expectations, Meets Expectations, Needs Improvement, and Unsatisfactory.".format(
                    c=_clause(3, 2)
                ),
                "{c} Completed reviews must be submitted to Human Resources within {d} "
                "of the review meeting.".format(c=_clause(3, 3), d=_days(5, 10)),
            ],
        ),
        (
            "4. Performance Improvement Plans",
            [
                "{c} Employees rated Needs Improvement or Unsatisfactory must be placed on "
                "a Performance Improvement Plan (PIP) within {d} of the review.".format(
                    c=_clause(4, 1), d=_days(10, 15)
                ),
                "{c} PIPs must include specific objectives, support resources, a timeline "
                "of 30 to 90 days, and consequences of not meeting expectations.".format(
                    c=_clause(4, 2)
                ),
                "{c} Progress under the PIP must be reviewed at least bi-weekly by the "
                "employee's manager.".format(c=_clause(4, 3)),
            ],
        ),
    ]


def _data_protection():
    return [
        (
            "1. Scope and Legal Basis",
            [
                "This policy establishes the Company's requirements for protecting personal "
                "data of employees, applicants, customers, and business contacts. It ensures "
                "compliance with applicable data protection and privacy laws.",
                "The Company acts as a data controller for employee and applicant personal "
                "data and must process such data lawfully, fairly, and transparently.",
            ],
        ),
        (
            "2. Data Processing Principles",
            [
                "{c} Personal data must be collected for specified, explicit, and legitimate "
                "purposes and not further processed in a manner incompatible with those "
                "purposes.".format(c=_clause(2, 1)),
                "{c} Data minimization: only personal data that is adequate, relevant, and "
                "limited to what is necessary for the stated purpose may be collected.".format(
                    c=_clause(2, 2)
                ),
                "{c} Personal data must be kept accurate and up to date. Employees are "
                "responsible for notifying Human Resources of changes to their personal "
                "information within {d}.".format(c=_clause(2, 3), d=_days(5, 15)),
            ],
        ),
        (
            "3. Employee Data Rights",
            [
                "{c} Employees have the right to access their personal data held by the "
                "Company. Access requests must be fulfilled within {d} of receipt.".format(
                    c=_clause(3, 1), d=_days(20, 30)
                ),
                "{c} Employees may request correction of inaccurate personal data or "
                "deletion of data that is no longer necessary for the purpose for which "
                "it was collected.".format(c=_clause(3, 2)),
            ],
        ),
        (
            "4. Data Breach Management",
            [
                "{c} Any suspected personal data breach must be reported to the IT and "
                "Security department within {h} of discovery.".format(
                    c=_clause(4, 1), h=_hours(4, 24)
                ),
                "{c} The IT and Security department must assess the breach and determine "
                "notification requirements within {d}.".format(
                    c=_clause(4, 2), d=_days(1, 3)
                ),
                "{c} Affected individuals must be notified without undue delay where the "
                "breach is likely to result in a significant risk to their rights.".format(
                    c=_clause(4, 3)
                ),
            ],
        ),
    ]


def _records_retention():
    return [
        (
            "1. Scope",
            [
                "This policy governs the creation, storage, retention, and disposal of "
                "all Company records, whether physical or electronic. It ensures compliance "
                "with legal, regulatory, and business requirements.",
            ],
        ),
        (
            "2. Retention Periods",
            [
                "{c} Employee personnel files must be retained for a minimum of 7 years "
                "from the date of separation.".format(c=_clause(2, 1)),
                "{c} Payroll and tax records must be retained for at least 7 years from "
                "the date of the relevant tax filing.".format(c=_clause(2, 2)),
                "{c} Recruitment records for non-hired candidates must be retained for "
                "at least 2 years from the date of the hiring decision.".format(
                    c=_clause(2, 3)
                ),
                "{c} Training records must be retained for the duration of employment "
                "plus 3 years.".format(c=_clause(2, 4)),
            ],
        ),
        (
            "3. Disposal",
            [
                "{c} Records that have exceeded their retention period must be disposed of "
                "securely within {d} unless subject to a legal hold.".format(
                    c=_clause(3, 1), d=_days(30, 60)
                ),
                "{c} Electronic records must be permanently deleted using approved data "
                "destruction methods. Physical records must be cross-cut shredded.".format(
                    c=_clause(3, 2)
                ),
            ],
        ),
    ]


def _it_acceptable_use():
    return [
        (
            "1. Purpose and Scope",
            [
                "This policy establishes the requirements for acceptable use of Company "
                "information systems, networks, devices, and data. It applies to all "
                "employees, contractors, and third parties with access to Company "
                "technology resources.",
            ],
        ),
        (
            "2. Acceptable Use",
            [
                "{c} Company technology resources are provided for business purposes. "
                "Limited personal use is permitted provided it does not interfere with "
                "job performance or violate any Company policy.".format(c=_clause(2, 1)),
                "{c} Employees must not install unauthorized software on Company devices "
                "without approval from the IT and Security department.".format(c=_clause(2, 2)),
                "{c} Employees must not attempt to bypass security controls, access "
                "unauthorized systems, or share login credentials.".format(c=_clause(2, 3)),
            ],
        ),
        (
            "3. Password and Access Management",
            [
                "{c} Passwords must be at least 12 characters long and include a mix of "
                "upper and lowercase letters, numbers, and special characters.".format(
                    c=_clause(3, 1)
                ),
                "{c} Passwords must be changed every {d} and must not be reused within "
                "the last 10 password cycles.".format(c=_clause(3, 2), d=_days(60, 90)),
                "{c} Multi-factor authentication must be enabled for all remote access "
                "and for systems containing sensitive data.".format(c=_clause(3, 3)),
            ],
        ),
        (
            "4. Monitoring",
            [
                "{c} The Company reserves the right to monitor all use of Company "
                "technology resources, including email, internet activity, and file "
                "access, in accordance with applicable law.".format(c=_clause(4, 1)),
                "{c} Employees should have no expectation of privacy when using Company "
                "technology resources.".format(c=_clause(4, 2)),
            ],
        ),
        (
            "5. Incident Reporting",
            [
                "{c} Security incidents, including suspected malware, phishing attempts, "
                "and unauthorized access, must be reported to the IT and Security "
                "department within {h}.".format(c=_clause(5, 1), h=_hours(1, 4)),
            ],
        ),
    ]


def _social_media():
    return [
        (
            "1. Purpose",
            [
                "This policy provides guidelines for employee use of social media, both "
                "in a personal and professional capacity, to protect the Company's "
                "reputation, confidential information, and employee privacy.",
            ],
        ),
        (
            "2. Professional Use",
            [
                "{c} Only authorized employees may post on behalf of the Company on social "
                "media platforms. Authorization must be obtained from the Communications "
                "department in writing.".format(c=_clause(2, 1)),
                "{c} All Company social media content must be reviewed and approved before "
                "publication.".format(c=_clause(2, 2)),
            ],
        ),
        (
            "3. Personal Use",
            [
                "{c} Employees must not disclose confidential Company information, trade "
                "secrets, or proprietary data on personal social media accounts.".format(
                    c=_clause(3, 1)
                ),
                "{c} Employees who identify themselves as Company employees on personal "
                "accounts must include a disclaimer stating that views expressed are their "
                "own and do not represent the Company.".format(c=_clause(3, 2)),
                "{c} Personal social media use during work hours must not interfere with "
                "job responsibilities.".format(c=_clause(3, 3)),
            ],
        ),
    ]


def _recruitment():
    return [
        (
            "1. Overview",
            [
                "This policy establishes standards for recruiting, interviewing, and "
                "selecting candidates to ensure a fair, consistent, and legally compliant "
                "hiring process.",
            ],
        ),
        (
            "2. Job Posting Requirements",
            [
                "{c} All open positions must be posted internally for at least {d} before "
                "external recruitment begins, unless a waiver is approved by the VP of "
                "Human Resources.".format(c=_clause(2, 1), d=_days(3, 7)),
                "{c} Job descriptions must include essential functions, minimum "
                "qualifications, preferred qualifications, and the assigned pay grade.".format(
                    c=_clause(2, 2)
                ),
            ],
        ),
        (
            "3. Interview Process",
            [
                "{c} All interviewers must complete unconscious bias training before "
                "participating in the interview process.".format(c=_clause(3, 1)),
                "{c} A standardized interview scorecard must be used for all candidates "
                "for the same position to ensure consistent evaluation.".format(
                    c=_clause(3, 2)
                ),
                "{c} At least two interviewers must participate in each hiring decision.".format(
                    c=_clause(3, 3)
                ),
            ],
        ),
        (
            "4. Background Checks",
            [
                "{c} Background checks are required for all final candidates and must be "
                "completed before the start date. Checks include employment verification, "
                "education verification, and criminal history screening.".format(
                    c=_clause(4, 1)
                ),
                "{c} Background check results must be reviewed by Human Resources. Adverse "
                "findings are assessed on a case-by-case basis considering the nature of "
                "the role and the nature of the finding.".format(c=_clause(4, 2)),
            ],
        ),
    ]


def _dei_policy():
    return [
        (
            "1. Commitment",
            [
                "The Company is committed to fostering a diverse, equitable, and inclusive "
                "workplace where all employees feel valued and empowered to contribute. "
                "This policy applies to all aspects of employment including hiring, "
                "promotion, compensation, training, and termination.",
            ],
        ),
        (
            "2. Diversity Goals",
            [
                "{c} The Company will establish and track annual diversity goals for "
                "representation across all levels of the organization.".format(c=_clause(2, 1)),
                "{c} Hiring managers must ensure diverse candidate slates for all open "
                "positions. At least {p} of candidates in the final interview round should "
                "represent underrepresented groups.".format(
                    c=_clause(2, 2), p=_percent(25, 50)
                ),
            ],
        ),
        (
            "3. Inclusive Practices",
            [
                "{c} All employees must complete annual DEI awareness training within "
                "{d} of assignment.".format(c=_clause(3, 1), d=_days(20, 30)),
                "{c} Employee Resource Groups (ERGs) are encouraged and will receive "
                "Company support including dedicated budget and executive sponsorship.".format(
                    c=_clause(3, 2)
                ),
            ],
        ),
        (
            "4. Accountability",
            [
                "{c} DEI metrics will be reviewed quarterly by the Executive Leadership "
                "team and included in the annual Company report.".format(c=_clause(4, 1)),
                "{c} Managers are accountable for fostering inclusive team environments "
                "and this will be reflected in their performance evaluations.".format(
                    c=_clause(4, 2)
                ),
            ],
        ),
    ]


def _grievance():
    return [
        (
            "1. Purpose",
            [
                "This procedure provides a formal mechanism for employees to raise "
                "concerns, complaints, or disputes related to their employment. The "
                "Company is committed to resolving grievances fairly and promptly.",
            ],
        ),
        (
            "2. Informal Resolution",
            [
                "{c} Employees are encouraged to first attempt to resolve concerns "
                "directly with the relevant party or their immediate supervisor.".format(
                    c=_clause(2, 1)
                ),
                "{c} If informal resolution is not possible or appropriate, the employee "
                "may file a formal grievance.".format(c=_clause(2, 2)),
            ],
        ),
        (
            "3. Formal Grievance Process",
            [
                "{c} A written grievance must be submitted to Human Resources within {d} "
                "of the event or situation giving rise to the complaint.".format(
                    c=_clause(3, 1), d=_days(10, 30)
                ),
                "{c} Human Resources will acknowledge receipt within {d} and assign an "
                "investigator.".format(c=_clause(3, 2), d=_days(2, 5)),
                "{c} The investigation must be completed within {d}. The employee will "
                "be notified of the outcome in writing within {d2} of completion.".format(
                    c=_clause(3, 3), d=_days(15, 30), d2=_days(3, 5)
                ),
            ],
        ),
        (
            "4. Appeal",
            [
                "{c} Employees may appeal the outcome by submitting a written appeal to "
                "the VP of Human Resources within {d} of receiving the decision.".format(
                    c=_clause(4, 1), d=_days(5, 10)
                ),
                "{c} The appeal will be reviewed by a senior leader not involved in the "
                "original decision. The appeal decision is final.".format(c=_clause(4, 2)),
            ],
        ),
    ]


def _whistleblower():
    return [
        (
            "1. Policy Statement",
            [
                "The Company is committed to maintaining an open culture where employees "
                "and stakeholders can raise concerns about wrongdoing without fear of "
                "retaliation. This policy provides safe channels for reporting suspected "
                "violations of law, regulation, or Company policy.",
            ],
        ),
        (
            "2. Reporting Channels",
            [
                "{c} Concerns may be raised through the confidential ethics hotline, "
                "the online reporting portal, or directly with the Ethics Officer.".format(
                    c=_clause(2, 1)
                ),
                "{c} Anonymous reports will be accepted and investigated to the extent "
                "possible given the information provided.".format(c=_clause(2, 2)),
            ],
        ),
        (
            "3. Investigation Process",
            [
                "{c} An initial assessment must be completed within {d} of receipt. "
                "The reporter must be notified of the outcome within {d2}.".format(
                    c=_clause(3, 1), d=_days(5, 10), d2=_days(30, 60)
                ),
                "{c} Investigations must be conducted by individuals independent of the "
                "area under investigation.".format(c=_clause(3, 2)),
            ],
        ),
        (
            "4. Non-Retaliation",
            [
                "{c} Retaliation against any employee who reports a concern in good faith "
                "is strictly prohibited and will result in disciplinary action up to and "
                "including termination.".format(c=_clause(4, 1)),
                "{c} Employees who believe they have been retaliated against should report "
                "the retaliation through the same channels used for the original report.".format(
                    c=_clause(4, 2)
                ),
            ],
        ),
    ]


def _disciplinary():
    return [
        (
            "1. Purpose",
            [
                "This procedure establishes a fair and consistent process for addressing "
                "employee misconduct, policy violations, and performance deficiencies. "
                "It applies to all regular employees beyond their probationary period.",
            ],
        ),
        (
            "2. Progressive Discipline Steps",
            [
                "{c} Step 1 - Verbal Warning: A documented verbal warning for the first "
                "occurrence of a minor violation. The warning must be recorded in the "
                "employee's personnel file.".format(c=_clause(2, 1)),
                "{c} Step 2 - Written Warning: A formal written warning for repeated "
                "violations or a more serious first offense. The employee must acknowledge "
                "receipt within {d}.".format(c=_clause(2, 2), d=_days(2, 5)),
                "{c} Step 3 - Final Written Warning: Issued for continued violations "
                "after a written warning or for serious misconduct. This warning must "
                "specify that further violations may result in termination.".format(
                    c=_clause(2, 3)
                ),
                "{c} Step 4 - Termination: Employment may be terminated following the "
                "progressive discipline process or immediately for gross misconduct.".format(
                    c=_clause(2, 4)
                ),
            ],
        ),
        (
            "3. Gross Misconduct",
            [
                "{c} The following may constitute gross misconduct warranting immediate "
                "termination without progressive discipline: theft, violence, harassment, "
                "intoxication at work, falsification of records, and serious safety "
                "violations.".format(c=_clause(3, 1)),
                "{c} Decisions to terminate for gross misconduct must be reviewed by Human "
                "Resources and Legal and Compliance before being communicated to the "
                "employee.".format(c=_clause(3, 2)),
            ],
        ),
    ]


def _offboarding():
    return [
        (
            "1. Purpose",
            [
                "This policy establishes the procedures for managing employee separations, "
                "whether voluntary or involuntary, to ensure a smooth transition, protect "
                "Company assets, and comply with legal requirements.",
            ],
        ),
        (
            "2. Voluntary Resignation",
            [
                "{c} Employees are expected to provide at least {d} written notice of "
                "resignation. Managers and above should provide {d2} notice.".format(
                    c=_clause(2, 1), d=_days(10, 15), d2=_days(20, 30)
                ),
                "{c} The resigning employee's manager must notify Human Resources within "
                "{d} of receiving the resignation notice.".format(
                    c=_clause(2, 2), d=_days(1, 2)
                ),
            ],
        ),
        (
            "3. Exit Procedures",
            [
                "{c} An exit interview must be offered to all departing employees and "
                "conducted by Human Resources.".format(c=_clause(3, 1)),
                "{c} All Company property must be returned on or before the last day of "
                "employment, including laptops, ID badges, keys, credit cards, and any "
                "confidential documents.".format(c=_clause(3, 2)),
                "{c} IT access must be revoked by end of business on the employee's last "
                "day. For involuntary separations, access must be revoked immediately.".format(
                    c=_clause(3, 3)
                ),
            ],
        ),
        (
            "4. Final Pay",
            [
                "{c} Final paychecks, including accrued PTO payout, will be issued in "
                "accordance with applicable state law, but no later than {d} after the "
                "separation date.".format(c=_clause(4, 1), d=_days(5, 15)),
                "{c} Benefits continuation information (COBRA or equivalent) will be "
                "mailed to the departing employee within {d} of separation.".format(
                    c=_clause(4, 2), d=_days(10, 14)
                ),
            ],
        ),
    ]


def _emergency_preparedness():
    return [
        (
            "1. Purpose",
            [
                "This plan establishes procedures for responding to workplace emergencies "
                "including natural disasters, fires, workplace violence, and other critical "
                "incidents. It applies to all employees and visitors at Company facilities.",
            ],
        ),
        (
            "2. Emergency Response Team",
            [
                "{c} Each facility must designate an Emergency Response Team (ERT) "
                "consisting of floor wardens, first aid responders, and a site coordinator.".format(
                    c=_clause(2, 1)
                ),
                "{c} ERT members must receive specialized training annually and participate "
                "in all emergency drills.".format(c=_clause(2, 2)),
            ],
        ),
        (
            "3. Evacuation Procedures",
            [
                "{c} Evacuation routes must be posted in all common areas and reviewed "
                "with employees during orientation and annual safety training.".format(
                    c=_clause(3, 1)
                ),
                "{c} Employees with mobility limitations must have personalized evacuation "
                "plans developed in coordination with the Safety Officer.".format(
                    c=_clause(3, 2)
                ),
                "{c} Evacuation drills must be conducted at least twice per year with "
                "results documented and reviewed by the Operations department.".format(
                    c=_clause(3, 3)
                ),
            ],
        ),
        (
            "4. Communication",
            [
                "{c} The Company maintains an emergency notification system to alert all "
                "employees via text, email, and phone in the event of a critical incident.".format(
                    c=_clause(4, 1)
                ),
                "{c} Employees must ensure their contact information is current in the "
                "HR management system at all times.".format(c=_clause(4, 2)),
            ],
        ),
    ]


def _business_continuity():
    return [
        (
            "1. Purpose",
            [
                "This policy establishes the framework for ensuring continuity of critical "
                "business operations during and after disruptive events. It applies to all "
                "departments and business functions.",
            ],
        ),
        (
            "2. Business Impact Analysis",
            [
                "{c} Each department must complete a Business Impact Analysis (BIA) "
                "identifying critical functions, recovery priorities, and maximum "
                "tolerable downtime.".format(c=_clause(2, 1)),
                "{c} The BIA must be reviewed and updated at least annually or following "
                "significant organizational changes.".format(c=_clause(2, 2)),
            ],
        ),
        (
            "3. Continuity Plans",
            [
                "{c} Documented Business Continuity Plans (BCPs) are required for all "
                "functions identified as critical in the BIA.".format(c=_clause(3, 1)),
                "{c} BCPs must include: alternate work locations, communication protocols, "
                "key personnel and their backups, technology recovery steps, and vendor "
                "dependencies.".format(c=_clause(3, 2)),
                "{c} BCPs must be tested at least annually through tabletop exercises or "
                "live simulations. Test results must be documented and shared with "
                "Executive Leadership.".format(c=_clause(3, 3)),
            ],
        ),
        (
            "4. Recovery Objectives",
            [
                "{c} Recovery Time Objectives (RTOs) for critical systems must not exceed "
                "{d}.".format(c=_clause(4, 1), d=_days(1, 5)),
                "{c} Recovery Point Objectives (RPOs) must be defined for all critical "
                "data and must not exceed {h}.".format(c=_clause(4, 2), h=_hours(1, 24)),
            ],
        ),
    ]


def _vendor_management():
    return [
        (
            "1. Purpose",
            [
                "This policy establishes the framework for managing risks arising from "
                "the Company's reliance on third-party service providers, including "
                "outsourced functions and technology vendors.",
            ],
        ),
        (
            "2. Vendor Assessment",
            [
                "{c} A risk assessment must be completed for all new vendor engagements "
                "with an annual contract value exceeding $50,000.".format(c=_clause(2, 1)),
                "{c} Assessments must evaluate the vendor's financial stability, data "
                "security practices, compliance with applicable regulations, and business "
                "continuity capabilities.".format(c=_clause(2, 2)),
            ],
        ),
        (
            "3. Ongoing Monitoring",
            [
                "{c} Service Level Agreements (SLAs) must be reviewed at least quarterly. "
                "Persistent SLA breaches must be escalated to the vendor relationship "
                "owner and the Operations department.".format(c=_clause(3, 1)),
                "{c} An annual review must be conducted for all vendors handling employee "
                "data or providing critical business services.".format(c=_clause(3, 2)),
            ],
        ),
        (
            "4. Contract Requirements",
            [
                "{c} All vendor contracts must include data protection clauses, "
                "confidentiality requirements, and termination provisions.".format(
                    c=_clause(4, 1)
                ),
                "{c} Contracts for services involving personal data must include a data "
                "processing agreement.".format(c=_clause(4, 2)),
            ],
        ),
    ]


def _confidentiality_ip():
    return [
        (
            "1. Scope",
            [
                "This policy governs the protection of the Company's intellectual property, "
                "trade secrets, and confidential information. It applies to all employees, "
                "contractors, and interns from the date of hire through and beyond separation.",
            ],
        ),
        (
            "2. Confidential Information",
            [
                "{c} Confidential information includes but is not limited to: business "
                "strategies, financial data, customer lists, product designs, source code, "
                "employee records, and any information marked as confidential.".format(
                    c=_clause(2, 1)
                ),
                "{c} Employees must sign a Confidentiality and Intellectual Property "
                "Agreement as a condition of employment.".format(c=_clause(2, 2)),
            ],
        ),
        (
            "3. Intellectual Property",
            [
                "{c} All inventions, designs, software, and creative works produced by "
                "employees during the course of their employment are the property of "
                "the Company.".format(c=_clause(3, 1)),
                "{c} Employees must disclose any inventions or creative works to their "
                "manager and the Legal and Compliance department within {d} of creation.".format(
                    c=_clause(3, 2), d=_days(10, 20)
                ),
            ],
        ),
        (
            "4. Non-Compete and Non-Solicitation",
            [
                "{c} Employees in designated roles may be subject to non-compete "
                "restrictions for a period of 12 months following separation, to the "
                "extent permitted by applicable law.".format(c=_clause(4, 1)),
                "{c} All employees are subject to a non-solicitation restriction of "
                "12 months following separation, prohibiting solicitation of Company "
                "employees or clients.".format(c=_clause(4, 2)),
            ],
        ),
    ]


def _drug_alcohol():
    return [
        (
            "1. Policy Statement",
            [
                "The Company is committed to providing a drug-free and alcohol-free "
                "workplace. This policy prohibits the use, possession, distribution, or "
                "sale of illegal drugs or unauthorized alcohol on Company premises or "
                "while conducting Company business.",
            ],
        ),
        (
            "2. Prohibited Conduct",
            [
                "{c} The use or possession of illegal drugs on Company premises or during "
                "work hours is strictly prohibited and constitutes grounds for immediate "
                "termination.".format(c=_clause(2, 1)),
                "{c} Reporting to work or performing job duties while impaired by drugs "
                "or alcohol is prohibited.".format(c=_clause(2, 2)),
                "{c} The use of prescription medications that may impair job performance "
                "must be disclosed to Human Resources so that reasonable accommodations "
                "can be considered.".format(c=_clause(2, 3)),
            ],
        ),
        (
            "3. Testing",
            [
                "{c} The Company may conduct drug and alcohol testing in the following "
                "circumstances: pre-employment, reasonable suspicion, post-accident, "
                "and random testing for safety-sensitive positions.".format(c=_clause(3, 1)),
                "{c} Refusal to submit to a required test will be treated as a positive "
                "result and may result in disciplinary action up to and including "
                "termination.".format(c=_clause(3, 2)),
            ],
        ),
    ]


def _attendance():
    return [
        (
            "1. Purpose",
            [
                "This policy establishes expectations for employee attendance and "
                "punctuality to ensure adequate staffing, minimize disruption, and "
                "maintain productivity.",
            ],
        ),
        (
            "2. Expectations",
            [
                "{c} Employees are expected to report to work on time and as scheduled. "
                "Tardiness is defined as arriving more than 5 minutes after the scheduled "
                "start time.".format(c=_clause(2, 1)),
                "{c} Employees must notify their supervisor of an absence or late arrival "
                "as soon as possible, and no later than {h} before the scheduled start "
                "time.".format(c=_clause(2, 2), h=_hours(1, 2)),
            ],
        ),
        (
            "3. Excessive Absences",
            [
                "{c} More than 3 unexcused absences in a 90-day period will result in "
                "a verbal warning. Additional occurrences will follow the progressive "
                "discipline process outlined in the Disciplinary Action Procedure.".format(
                    c=_clause(3, 1)
                ),
                "{c} Absences due to approved leave (PTO, FMLA, ADA accommodations) are "
                "not counted as unexcused absences.".format(c=_clause(3, 2)),
            ],
        ),
    ]


def _dress_code():
    return [
        (
            "1. Purpose",
            [
                "This policy provides guidance on appropriate workplace attire to maintain "
                "a professional image consistent with the Company's business environment "
                "and client expectations.",
            ],
        ),
        (
            "2. General Guidelines",
            [
                "{c} The standard dress code is business casual. Employees should dress "
                "in clean, neat, and appropriate attire suitable for a professional "
                "office environment.".format(c=_clause(2, 1)),
                "{c} On designated casual days, employees may wear jeans and casual "
                "attire. Shorts, flip-flops, and torn clothing are not permitted at "
                "any time.".format(c=_clause(2, 2)),
            ],
        ),
        (
            "3. Client-Facing Roles",
            [
                "{c} Employees in client-facing roles must adhere to business professional "
                "dress standards when meeting with clients or attending external events.".format(
                    c=_clause(3, 1)
                ),
                "{c} Department managers may establish additional dress requirements "
                "appropriate to their business function with approval from Human "
                "Resources.".format(c=_clause(3, 2)),
            ],
        ),
        (
            "4. Accommodations",
            [
                "{c} Religious and disability-related accommodations to the dress code "
                "will be made in accordance with applicable law. Requests should be "
                "directed to Human Resources.".format(c=_clause(4, 1)),
            ],
        ),
    ]


def _workers_comp():
    return [
        (
            "1. Purpose",
            [
                "This policy outlines the Company's workers' compensation program and "
                "the procedures for reporting and managing work-related injuries and "
                "illnesses. It ensures compliance with applicable workers' compensation "
                "laws and regulations.",
            ],
        ),
        (
            "2. Coverage",
            [
                "{c} All employees are covered by workers' compensation insurance from "
                "their first day of employment.".format(c=_clause(2, 1)),
                "{c} Injuries or illnesses are compensable when they arise out of and "
                "in the course of employment.".format(c=_clause(2, 2)),
            ],
        ),
        (
            "3. Reporting Requirements",
            [
                "{c} Employees must report all work-related injuries or illnesses to "
                "their supervisor within {h} of occurrence.".format(
                    c=_clause(3, 1), h=_hours(4, 24)
                ),
                "{c} Supervisors must complete a First Report of Injury form and submit "
                "it to Human Resources within {d}.".format(
                    c=_clause(3, 2), d=_days(1, 2)
                ),
            ],
        ),
        (
            "4. Return to Work",
            [
                "{c} Employees returning from a workers' compensation leave must provide "
                "a medical release from their treating physician before resuming duties.".format(
                    c=_clause(4, 1)
                ),
                "{c} Modified duty assignments may be offered to facilitate early return "
                "to work, subject to medical restrictions.".format(c=_clause(4, 2)),
            ],
        ),
    ]


def _retirement():
    return [
        (
            "1. Purpose",
            [
                "This policy describes the Company's retirement savings plan, including "
                "eligibility, contribution matching, vesting schedules, and withdrawal "
                "provisions.",
            ],
        ),
        (
            "2. Eligibility and Enrollment",
            [
                "{c} All full-time and part-time employees working 20 or more hours per "
                "week are eligible to participate in the retirement plan after 30 days "
                "of employment.".format(c=_clause(2, 1)),
                "{c} Eligible employees are automatically enrolled at a default "
                "contribution rate of {p} of gross pay. Employees may change their "
                "contribution rate at any time.".format(c=_clause(2, 2), p=_percent(3, 6)),
            ],
        ),
        (
            "3. Company Match",
            [
                "{c} The Company matches employee contributions dollar-for-dollar up to "
                "{p} of the employee's gross pay.".format(c=_clause(3, 1), p=_percent(4, 6)),
                "{c} The Company match vests according to the following schedule: 1 year "
                "of service: 25%; 2 years: 50%; 3 years: 75%; 4 years: 100%.".format(
                    c=_clause(3, 2)
                ),
            ],
        ),
        (
            "4. Hardship Withdrawals",
            [
                "{c} Hardship withdrawals may be permitted for qualifying financial "
                "emergencies as defined by applicable regulations.".format(c=_clause(4, 1)),
                "{c} Hardship withdrawal requests must be submitted to the plan "
                "administrator with supporting documentation.".format(c=_clause(4, 2)),
            ],
        ),
    ]


def _learning_development():
    return [
        (
            "1. Purpose",
            [
                "This framework establishes the Company's approach to employee learning "
                "and professional development, including training programs, tuition "
                "assistance, and professional certification support.",
            ],
        ),
        (
            "2. Training Programs",
            [
                "{c} All employees must complete mandatory compliance training within "
                "{d} of hire and annually thereafter.".format(
                    c=_clause(2, 1), d=_days(20, 30)
                ),
                "{c} Department-specific training requirements are determined by the "
                "department head in coordination with Human Resources.".format(
                    c=_clause(2, 2)
                ),
            ],
        ),
        (
            "3. Tuition Assistance",
            [
                "{c} Full-time employees who have completed one year of service are "
                "eligible for tuition assistance up to $5,250 per calendar year for "
                "job-related coursework.".format(c=_clause(3, 1)),
                "{c} Tuition assistance must be pre-approved by the employee's manager "
                "and Human Resources. A minimum grade of B or equivalent is required "
                "for reimbursement.".format(c=_clause(3, 2)),
            ],
        ),
        (
            "4. Professional Certifications",
            [
                "{c} The Company will reimburse fees for approved professional "
                "certifications that are relevant to the employee's current role. "
                "Approval must be obtained from the department head before enrollment.".format(
                    c=_clause(4, 1)
                ),
                "{c} Employees who leave the Company within 12 months of receiving "
                "certification reimbursement may be required to repay the cost.".format(
                    c=_clause(4, 2)
                ),
            ],
        ),
    ]


def _handbook_acknowledgment():
    return [
        (
            "1. Purpose",
            [
                "This document confirms the employee's receipt and understanding of the "
                "Company's Employee Handbook and all policies referenced therein.",
            ],
        ),
        (
            "2. Acknowledgment Requirements",
            [
                "{c} All new employees must sign the Employee Handbook Acknowledgment "
                "form during their first day orientation.".format(c=_clause(2, 1)),
                "{c} Updated acknowledgments are required whenever significant policy "
                "changes are made. Employees must review and sign the acknowledgment "
                "within {d} of notification.".format(c=_clause(2, 2), d=_days(10, 15)),
            ],
        ),
        (
            "3. At-Will Employment",
            [
                "{c} The Employee Handbook does not constitute a contract of employment. "
                "Employment with the Company is at-will, meaning either the Company or "
                "the employee may terminate the employment relationship at any time, with "
                "or without cause or notice, subject to applicable law.".format(
                    c=_clause(3, 1)
                ),
                "{c} No manager or representative of the Company has the authority to "
                "enter into any agreement for employment for any specified period of time "
                "unless approved by the CEO in writing.".format(c=_clause(3, 2)),
            ],
        ),
    ]


def _recognition_rewards():
    return [
        (
            "1. Purpose",
            [
                "This policy establishes the Company's employee recognition and rewards "
                "program to acknowledge outstanding performance, service milestones, and "
                "contributions to Company values.",
            ],
        ),
        (
            "2. Recognition Programs",
            [
                "{c} Peer-to-peer recognition may be submitted at any time through the "
                "Company's recognition platform. Recognized employees receive points "
                "redeemable for gift cards and merchandise.".format(c=_clause(2, 1)),
                "{c} Manager spot awards of up to $250 may be given for exceptional "
                "contributions. Awards must be approved by the next-level manager.".format(
                    c=_clause(2, 2)
                ),
            ],
        ),
        (
            "3. Service Awards",
            [
                "{c} Service milestone awards are given at 5, 10, 15, 20, and 25 years "
                "of service. Award values increase with each milestone.".format(
                    c=_clause(3, 1)
                ),
                "{c} Service awards are presented during the annual Company meeting or "
                "at a department celebration.".format(c=_clause(3, 2)),
            ],
        ),
    ]


def _environmental():
    return [
        (
            "1. Purpose",
            [
                "This policy establishes the Company's commitment to environmental "
                "responsibility and sustainability. It applies to all operations, "
                "facilities, and business activities.",
            ],
        ),
        (
            "2. Waste Reduction",
            [
                "{c} All facilities must implement recycling programs for paper, plastics, "
                "electronics, and other recyclable materials.".format(c=_clause(2, 1)),
                "{c} Single-use plastics must be eliminated from Company-provided supplies "
                "and cafeteria services by {d}.".format(
                    c=_clause(2, 2), d="December 31, 2025"
                ),
            ],
        ),
        (
            "3. Energy Conservation",
            [
                "{c} All new facility leases and construction must target energy "
                "efficiency standards equivalent to LEED Silver or higher.".format(
                    c=_clause(3, 1)
                ),
                "{c} Employees should power down computers, monitors, and non-essential "
                "equipment at the end of each workday.".format(c=_clause(3, 2)),
            ],
        ),
    ]


# ---------------------------------------------------------------------------
# Document definitions -- exactly 30
# ---------------------------------------------------------------------------

DOCUMENT_DEFS = [
    # Workplace Conduct (5 docs)
    ("Employee Code of Conduct", "Workplace Conduct", _code_of_conduct),
    ("Anti-Harassment and Non-Discrimination Policy", "Workplace Conduct", _anti_harassment),
    ("Workplace Drug and Alcohol Policy", "Workplace Conduct", _drug_alcohol),
    ("Attendance and Punctuality Standards", "Workplace Conduct", _attendance),
    ("Employee Dress Code Policy", "Workplace Conduct", _dress_code),
    # Benefits and Leave (5 docs)
    ("Paid Time Off Policy", "Benefits and Leave", _pto_policy),
    ("Family and Medical Leave Policy", "Benefits and Leave", _family_medical_leave),
    ("Employee Benefits Overview", "Benefits and Leave", _employee_benefits),
    ("Workers Compensation Policy", "Benefits and Leave", _workers_comp),
    ("Retirement Savings Plan Policy", "Benefits and Leave", _retirement),
    # Operations and Safety (5 docs)
    ("Workplace Safety and Health Policy", "Operations and Safety", _workplace_safety),
    ("Emergency Preparedness and Response Plan", "Operations and Safety", _emergency_preparedness),
    ("Business Continuity Policy", "Operations and Safety", _business_continuity),
    ("Vendor and Contractor Management Policy", "Operations and Safety", _vendor_management),
    ("Environmental Sustainability Policy", "Operations and Safety", _environmental),
    # Employment Terms (5 docs)
    ("New Employee Onboarding Procedures", "Employment Terms", _onboarding),
    ("Compensation and Pay Structure Policy", "Employment Terms", _compensation),
    ("Remote Work and Telecommuting Policy", "Employment Terms", _remote_work),
    ("Employee Recognition and Rewards Program", "Employment Terms", _recognition_rewards),
    ("Employee Handbook Acknowledgment", "Employment Terms", _handbook_acknowledgment),
    # Data and Privacy (5 docs)
    ("Data Protection and Privacy Policy", "Data and Privacy", _data_protection),
    ("Records Retention and Disposal Policy", "Data and Privacy", _records_retention),
    ("IT Acceptable Use Policy", "Data and Privacy", _it_acceptable_use),
    ("Social Media and Communications Policy", "Data and Privacy", _social_media),
    ("Intellectual Property and Confidentiality Policy", "Data and Privacy", _confidentiality_ip),
    # HR Compliance (5 docs)
    ("Performance Management Framework", "HR Compliance", _performance_management),
    ("Recruitment and Hiring Standards", "HR Compliance", _recruitment),
    ("Whistleblower Protection Policy", "HR Compliance", _whistleblower),
    ("Diversity Equity and Inclusion Policy", "HR Compliance", _dei_policy),
    ("Employee Separation and Offboarding Policy", "HR Compliance", _offboarding),
]


def _slugify(title):
    slug = title.lower()
    allowed = "abcdefghijklmnopqrstuvwxyz0123456789 "
    slug = "".join(c if c in allowed else " " for c in slug)
    return "-".join(slug.split())


def _random_date(start_year=2023, end_year=2025):
    start = date(start_year, 1, 1)
    end = date(end_year, 12, 31)
    delta = (end - start).days
    return start + timedelta(days=random.randint(0, delta))


def _build_frontmatter(doc_id, title, doc_type, department, applies_to):
    effective = _random_date(2023, 2025)
    review = effective + timedelta(days=random.choice([180, 365, 730]))
    version = "{}.{}".format(random.randint(1, 5), random.randint(0, 9))
    lines = [
        "---",
        "doc_id: \"{}\"".format(doc_id),
        "title: \"{}\"".format(title),
        "doc_type: \"{}\"".format(doc_type),
        "effective_date: \"{}\"".format(effective.isoformat()),
        "department: \"{}\"".format(department),
        "applies_to: \"{}\"".format(applies_to),
        "version: \"{}\"".format(version),
        "status: \"Active\"",
        "review_date: \"{}\"".format(review.isoformat()),
        "---",
    ]
    return "\n".join(lines)


def _build_body(sections):
    parts = []
    for heading, paragraphs in sections:
        parts.append("## {}".format(heading))
        parts.append("")
        for para in paragraphs:
            wrapped = textwrap.fill(para, width=90)
            parts.append(wrapped)
            parts.append("")
    return "\n".join(parts)


def _pad_body(body, min_words=500):
    extra_sections = [
        (
            "Governance and Oversight",
            [
                "Senior leadership retains ultimate responsibility for the matters "
                "covered by this document. Day-to-day oversight is delegated to the "
                "relevant department head as specified in the Company's organizational "
                "chart.",
                "The policy owner must present a summary of compliance status, key "
                "metrics, and any concerns to the Executive Leadership team at least "
                "annually.",
                "Any material exceptions to this policy must be approved by the "
                "relevant VP or department head and recorded in the policy exception "
                "log. Exceptions are valid for a maximum period of 12 months and must "
                "be reviewed before renewal.",
            ],
        ),
        (
            "Review and Amendment",
            [
                "This document must be reviewed at least annually or following a "
                "material change in law, business structure, or organizational needs. "
                "The review must be documented and signed off by the policy owner.",
                "Amendments must follow the Company's Document Change Control Procedure. "
                "All employees affected by changes must be notified within {d} and must "
                "acknowledge receipt.".format(d=_days(10, 20)),
                "Previous versions of this document must be retained in the Company's "
                "policy management system for audit and reference purposes.",
            ],
        ),
        (
            "Definitions and Interpretation",
            [
                "For the purposes of this document, the following definitions apply "
                "unless the context requires otherwise:",
                "\"Company\" means the parent entity and all subsidiaries. \"Employee\" "
                "means any individual employed by the Company on a full-time, part-time, "
                "or temporary basis. \"Manager\" means any individual with direct reports "
                "or supervisory responsibilities.",
                "\"Business Day\" means any day other than a Saturday, Sunday, or Company-"
                "observed holiday. \"Effective Date\" means the date from which this "
                "document takes effect, as specified in the document header.",
            ],
        ),
        (
            "Related Documents",
            [
                "This document should be read in conjunction with the Employee Handbook, "
                "the Code of Conduct, and any related departmental procedures referenced "
                "within.",
                "Where there is a conflict between this document and any applicable law "
                "or regulation, the law or regulation takes precedence. Any such conflict "
                "must be reported to the Legal and Compliance department for resolution.",
            ],
        ),
    ]

    word_count = len(body.split())
    idx = 0
    while word_count < min_words and idx < len(extra_sections):
        heading, paragraphs = extra_sections[idx]
        section_num = random.randint(6, 12)
        heading = "{}. {}".format(
            section_num,
            heading.split(". ", 1)[-1] if ". " in heading else heading,
        )
        body += "\n## {}\n\n".format(heading)
        for para in paragraphs:
            wrapped = textwrap.fill(para, width=90)
            body += wrapped + "\n\n"
        word_count = len(body.split())
        idx += 1

    return body


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    print("Generating 30 policy documents in: {}".format(OUTPUT_DIR))

    for i, (title, doc_type, body_builder) in enumerate(DOCUMENT_DEFS):
        doc_num = i + 1
        doc_id = "POL-{:03d}".format(doc_num)

        department = random.choice(DEPARTMENTS)
        applies_to = random.choice(APPLIES_TO)

        frontmatter = _build_frontmatter(doc_id, title, doc_type, department, applies_to)
        sections = body_builder()
        body = _build_body(sections)

        min_words = random.randint(500, 800)
        body = _pad_body(body, min_words=min_words)

        slug = _slugify(title)
        filename = "{}-{}.md".format(doc_id, slug)
        filepath = os.path.join(OUTPUT_DIR, filename)

        content = "{}\n\n# {}\n\n{}".format(frontmatter, title, body)

        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)

        word_count = len(content.split())
        print("  [{:2d}/30] {} ({} words)".format(doc_num, filename, word_count))

    print("\nDone. Generated 30 documents.")


if __name__ == "__main__":
    main()
