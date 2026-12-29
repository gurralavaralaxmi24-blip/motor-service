import { Component, ChangeDetectorRef, inject } from '@angular/core';
import { FormsModule } from '@angular/forms';

@Component({
  selector: 'app-home',
  standalone: true,
  imports: [FormsModule],
  templateUrl: './home.html',
  styleUrl: './home.css'
})
export class Home {
  step = 0;
  booked = false;
  adminBookings: any[] = [];
  private cdr = inject(ChangeDetectorRef);

  name = '';
  phone = '';
  village = '';
  depth = '';
  motorType = '';
  problem = '';

  loginPhone = '';
  loginPassword = '';
  password = '';
  adminUnlocked = false;

  async openAdmin () {
    if (this.loginPhone !== '9398982010')
    { return;}
    if (!this.adminUnlocked && prompt('Admin password') !== 'Varam@8421') { alert('Wrong password'); return; }
this.adminUnlocked = true;
  this.step = 7;
  const res = await fetch('https://motor-service-e8lz.onrender.com/api/bookings');
  const data = await res.json();
  this.adminBookings = [...data].reverse();
  this.cdr.detectChanges();
}
async deleteBooking(id: number) {
  await fetch('https://motor-service-e8lz.onrender.com/api/bookings/' + id, { method: 'DELETE' });
  this.openAdmin();
}
  constructor() {
    const savedBooking = localStorage.getItem('myBooking');

    if (savedBooking) {
      const booking = JSON.parse(savedBooking);
      this.name = booking.name;
      this.phone = booking.phone;
      this.village = booking.village;
      this.depth = booking.depth;
      this.motorType = booking.motorType;
      this.problem = booking.problem;
      this.booked = true;
    }

    const savedUser = localStorage.getItem('myUser');

    if (savedUser && !savedBooking) {
      const user = JSON.parse(savedUser);
      this.name = user.name;
      this.phone = user.phone;
      this.village = user.village;
    }
    fetch('https://motor-service-e8lz.onrender.com/api/bookings')
  .then(res => res.json())
  .then((data: any[]) => {
    const b = data.reverse().find(x => x.phone == this.phone);
    if (b) {
      this.name = b.name;
      this.village = b.vehicle;
      this.depth = b.date;
      this.motorType = b.service;
      this.problem = b.message;
      this.booked = true;
    }
  });
  }

  enterWebsite() {
    this.step = 2;
  }

  goCreateAccount() {
    this.step = 3;
  }

  goLogin() {
    this.step = 2;
  }

  logout() {
    this.loginPassword = '';
    this.step = 2;
  }

  createAccount() {
    if (this.name === '') {
      alert('Name enter cheyandi / పేరు ఇవ్వండి');
      return;
    }

    if (this.phone.length !== 10) {
      alert('10 digit Phone Number enter cheyandi / 10 అంకెల ఫోన్ నంబర్ ఇవ్వండి');
      return;
    }

    if (this.village === '') {
      alert('Village enter cheyandi / ఊరు ఇవ్వండి');
      return;
    }

    if (this.password === '') {
      alert('Password enter cheyandi / పాస్‌వర్డ్ ఇవ్వండి');
      return;
    }

    const user = {
      name: this.name,
      phone: this.phone,
      village: this.village,
      password: this.password
    };

    localStorage.setItem('myUser', JSON.stringify(user));

    alert('Account create ayindi / ఖాతా సృష్టించబడింది');
    this.step = 4;
  }

  login() {
    if (this.loginPhone.length !== 10) {
      alert('10 digit Phone Number enter cheyandi / 10 అంకెల ఫోన్ నంబర్ ఇవ్వండి');
      return;
    }

    if (this.loginPassword === '') {
      alert('Password enter cheyandi / పాస్‌వర్డ్ ఇవ్వండి');
      return;
    }

    const savedUser = localStorage.getItem('myUser');

    if (!savedUser) {
      alert('Account ledhu, mundu Create Account cheyandi / ఖాతా లేదు, ముందు ఖాతా సృష్టించండి');
      this.step = 3;
      return;
    }

    const user = JSON.parse(savedUser);

    if (this.loginPhone !== user.phone || this.loginPassword !== user.password) {
      alert('Phone leda Password tappu / ఫోన్ లేదా పాస్‌వర్డ్ తప్పు');
      return;
    }

    this.name = user.name;
    this.phone = user.phone;
    this.village = user.village;
    this.step = 6;
  }

  goBooking() {
    this.step = 4;
  }

  goMyBooking() {
    this.step = 5;
  }

  goWebsite() {
    this.step = 6;
  }

  async submitBooking() {
    if (this.name === '') {
      alert('Name enter cheyandi / పేరు ఇవ్వండి');
      return;
    }

    if (this.phone.length !== 10) {
      alert('10 digit Phone Number enter cheyandi / 10 అంకెల ఫోన్ నంబర్ ఇవ్వండి');
      return;
    }

    if (this.village === '') {
      alert('Village enter cheyandi / ఊరు ఇవ్వండి');
      return;
    }

    if (this.problem === '') {
      alert('Problem enter cheyandi / సమస్య ఇవ్వండి');
      return;
    }

    const booking = {
      name: this.name,
      phone: this.phone,
      village: this.village,
      depth: this.depth,
      motorType: this.motorType,
      problem: this.problem
    };

    try {
  const res = await fetch('https://motor-service-e8lz.onrender.com/api/bookings', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(booking)
  });

  if (res.ok) {
    this.booked = true;
  } else {
    alert('Booking failed: ' + res.status);
  }
} catch (e) {
  alert('Backend connect avvaledhu');
  console.error(e);
}

}
cancelBooking(){
  localStorage.removeItem('myBooking');
    this.booked = false;
    this.depth = '';
    this.motorType = '';
    this.problem = '';
  }

  sendWhatsApp() {
    const message =
      'New Booking / కొత్త బుకింగ్\n' +
      'Name / పేరు: ' + this.name + '\n' +
      'Phone / ఫోన్: ' + this.phone + '\n' +
      'Village / ఊరు: ' + this.village + '\n' +
      'Bore Depth / బోరు లోతు: ' + this.depth + '\n' +
      'Motor Type / మోటార్ రకం: ' + this.motorType + '\n' +
      'Problem / సమస్య: ' + this.problem;

    const url = 'https://wa.me/919912433579?text=' + encodeURIComponent(message);
    window.open(url, '_blank');
  }
}