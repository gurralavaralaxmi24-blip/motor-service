import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';

@Component({
  selector: 'app-contact',
  imports: [CommonModule, FormsModule],
  templateUrl: './contact.html',
  styleUrl: './contact.css'
})
export class Contact {
  form = {
    name: '',
    phone: '',
    vehicle: '',
    service: '',
    date: '',
    message: ''
  };

  success = '';
  error = '';

  async submit() {
    this.success = '';
    this.error = '';

    try {
      const res = await fetch('https://motor-service-e8lz.onrender.com/api/bookings', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(this.form)
      });

      if (!res.ok) throw new Error();

      this.success = 'Booking successful! We will call you soon.';
      this.form = { name: '', phone: '', vehicle: '', service: '', date: '', message: '' };
    } catch {
      this.error = 'Booking failed. Backend running undha check chey.';
    }
  }
}