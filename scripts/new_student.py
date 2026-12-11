"""Preview-only redesign of /new-student-application. All wording from the live page."""

APPLY = "https://sis.factsmgt.com/admissions-parent/home?districtCode=ccs-al&memberId=3143"
INFO = "https://ccs-al.client.renweb.com/oa/inquiry.cfm?memberid=3143"
CREATE = "https://ccs-al.client.renweb.com/oa/register.cfm?memberid=3143"

def new_student(ICON, IMG, NEW_TAB):
    return f'''
  <section class="gv ns-hero" data-scroll-dim aria-labelledby="ns-title">
    <div class="ns-hero-img" style="background-image: url('{IMG}covenant-114-9584701.jpg')" aria-hidden="true"></div>
    <div class="gv-wrap ns-hero-copy">
      <span class="gv-eyebrow">Admissions</span>
      <h1 id="ns-title">Welcome <br class="ns-br">New <br class="ns-br">Students!</h1>
      <p class="gv-lead">Explore how easy it is to become a part of Covenant Christian School and start your journey toward academic success and personal growth.</p>
      <div class="ns-hero-bottom">
        <div class="gv-actions">
          <!--apply:open--><a class="gv-btn gv-btn-gold" href="{APPLY}"{NEW_TAB}>Apply Now</a><!--/apply:open-->
          <!--apply:closed--><a class="gv-btn gv-btn-gold" href="tel:251-633-8055"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/></svg>Call the School Office</a><!--/apply:closed-->
          <a class="gv-btn gv-btn-ghost" href="{INFO}"{NEW_TAB}>Request More Information</a>
        </div>
      </div>
    </div>
    <a class="ns-scroll" href="#welcome" aria-label="Scroll to learn more"><span aria-hidden="true"></span></a>
  </section>

  <!--openhouse:before--><section class="gv gv-section gv-white" id="open-house" aria-labelledby="ns-oh-title">
    <div class="gv-wrap tu-acc-wrap">
      <div class="tu-head tu-center" data-reveal>
        <span class="gv-eyebrow">You&rsquo;re Invited</span>
        <h2 id="ns-oh-title">2027&ndash;2028 School Year Open House<span class="mv-dot" aria-hidden="true">.</span></h2>
        <p>Start in the gym to connect with a tour guide. You&rsquo;ll go on a guided tour of our campus, hear some information about our school, and make your way to the grade level classroom your student would be entering.</p>
      </div>
      <div style="max-width: 760px; margin: 0 auto;">
      <ol class="tu-dates" data-reveal><li><span class="tu-cal" aria-hidden="true"><b>Jan</b><i>14</i></span><div><strong>Open House</strong><span class="tu-when">Thursday, January 14, 2027 &middot; 4:30&ndash;6:30 p.m. &middot; Meet in the gym</span></div></li></ol>
      <p class="tu-fine" data-reveal>Applications open to Open House guests only on January 14, before they open to the public on January 15. Questions? Call the school office at <a class="ns-tel" href="tel:251-633-8055">251-633-8055</a>.</p>
      </div>
    </div>
  </section><!--/openhouse:before-->

  <section class="gv gv-section gv-white ns-welcome" id="welcome" aria-labelledby="ns-welcome-title">
    <div class="gv-wrap ns-welcome-grid">
      <div class="ns-welcome-text">
        <span class="gv-eyebrow" data-reveal>Academic Excellence &amp; Personal Growth</span>
        <h2 id="ns-welcome-title" data-reveal>Experience the Covenant Difference<span class="mv-dot" aria-hidden="true">.</span></h2>
        <p class="ns-statement" data-reveal>We look forward to welcoming you into our school family!</p>
        <p class="mv-body" data-reveal>Welcome to Covenant Christian School, and thank you for considering us for your student's education. Our goal is to provide exceptional educational services tailored to your child's needs. The application process is convenient and entirely online through our parent portal. Follow the simple steps below to complete your application today. For any questions about enrollment, please don't hesitate to reach out to our office at <a class="ns-tel" href="tel:251-633-8055">251-633-8055</a>.</p>
      </div>
      <div class="hm-frame ns-welcome-photo" data-reveal="left"><svg class="hm-frame-line" aria-hidden="true" focusable="false"><rect x="1" y="1" rx="4" ry="4"/></svg><img src="{IMG}covenant-149_1-9584696.jpg" alt="A smiling young boy climbing on the playground" loading="lazy"></div>
    </div>
  </section>

  <section class="gv gv-section gv-paper ns-how" id="how-to-apply" aria-labelledby="ns-how-title">
    <div class="gv-wrap ns-how-grid">
      <div class="ns-how-head" data-reveal>
        <h2 id="ns-how-title">How to Apply<span class="mv-dot" aria-hidden="true">.</span></h2>
        <p class="ns-how-note"><strong>Our application process begins in January.</strong> A non-refundable fee of $22.00 must be submitted with each application.</p>
        <!--apply:open--><a class="gv-btn gv-btn-gold" href="{APPLY}"{NEW_TAB}>Apply Now</a><!--/apply:open-->
        <!--apply:closed--><p class="ns-how-note">Online applications for the 2027&ndash;2028 school year open January 15. If you&rsquo;re interested in applying for the current school year, please call the school office at <a class="ns-tel" href="tel:251-633-8055">251-633-8055</a>.</p><!--/apply:closed-->
      </div>
      <div class="mv-timeline ns-journey">
        <div class="mv-track" aria-hidden="true"><span class="mv-progress"></span></div>
        <ol>
          <li data-reveal>
            <span class="mv-year">01</span>
            <h3>Apply for New Student(s)</h3>
            <p>Our application process begins in January. Applying is easy using our Online Application. Families are now required to apply online as it simplifies submission and provides parents a tool for tracking online the status of their admission after their application has been submitted. A non-refundable fee of $22.00 must be submitted with each application.</p>
          </li>
          <li data-reveal>
            <span class="mv-year">02</span>
            <h3>Create an Online Application</h3>
            <p>To begin the Online Application process, Create an Account. Then log in to your account and Create A New Student Application for your child. You will then have the flexibility to log in and out of your account and access your open application.</p>
            <p>After submitting the application, you will be able to track online your admissions status at the school by logging in to your account. There you will be able to print the completed applications, monitor when the school receives supplemental application forms and, if necessary, reprint the supplemental forms.</p>
            <a class="ns-link" href="{CREATE}"{NEW_TAB}>Create Application <span aria-hidden="true">&rarr;</span></a>
          </li>
          <li class="mv-now" data-reveal>
            <span class="mv-year">03</span>
            <h3>Need Some More Information?</h3>
            <p>If you need more information about the admissions process, want to schedule a tour, or have any questions, please contact our admissions office. We'll be happy to assist you and look forward to connecting with you soon!</p>
            <a class="ns-link" href="{INFO}"{NEW_TAB}>Request Information <span aria-hidden="true">&rarr;</span></a>
          </li>
        </ol>
      </div>
    </div>
  </section>

  <section class="gv gv-section ns-kinder" aria-labelledby="ns-kinder-title">
    <img class="mv-faith-eagle" src="{IMG}eagle-mark-white.png" alt="" width="900" height="321">
    <div class="gv-wrap ns-kinder-grid">
      <div class="hm-frame ns-kinder-photo" data-reveal="left"><svg class="hm-frame-line" aria-hidden="true" focusable="false"><rect x="1" y="1" rx="4" ry="4"/></svg><img src="{IMG}covenant-142-9598319.jpg" alt="A beaming young student putting together a puzzle in her classroom" loading="lazy"></div>
      <div data-reveal>
        <span class="gv-eyebrow">All you need to know</span>
        <h2 id="ns-kinder-title">Kinder Requirements<span class="mv-dot" aria-hidden="true">.</span></h2>
        <p class="ns-kinder-intro">Explore a few things about our kindergarten requirements to ensure a smooth application process and a successful start for your child.</p>
        <dl class="ns-ages">
          <div><dt>K3</dt><dd>Students must be 3 years old before September 1 and must be fully toilet trained</dd></div>
          <div><dt>K4</dt><dd>Students must be 4 years old before September 1</dd></div>
          <div><dt>K5</dt><dd>Students must be 5 years old before September 1</dd></div>
        </dl>
      </div>
    </div>
  </section>



  <section class="gv gv-section gv-white ns-legal" aria-label="Nondiscrimination policy">
    <div class="gv-wrap"><p>Covenant Christian School does not discriminate on the basis of race, color, national and ethnic origin in administration of its educational policies, admissions policies, scholarship and loan programs, and athletic and other school-administered programs.</p></div>
  </section>

  <section class="gv gv-band gv-band-parallax" aria-labelledby="ns-tour-title">
    <div class="gv-band-bg" style="background-image: url('{IMG}covenant-151_1-9523341.jpg')" aria-hidden="true"></div>
    <div class="gv-wrap" data-reveal>
      <h2 id="ns-tour-title">TOUR OUR CAMPUS</h2>
      <p class="gv-band-sub">Your child's exceptional education experience awaits.</p>
      <div class="gv-actions"><a class="gv-btn gv-btn-gold" href="/schedule-tour">SCHEDULE A TOUR</a></div>
    </div>
  </section>
'''
