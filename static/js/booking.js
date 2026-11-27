/* Interactive WhatsApp Booking, Modals, and Responsive Navigation */

document.addEventListener("DOMContentLoaded", () => {
  const body = document.body;

  // Initialize sensible default dates on all date inputs
  const today = new Date();
  const formatDate = (date) => date.toISOString().split("T")[0];
  const tomorrow = new Date(today);
  tomorrow.setDate(today.getDate() + 1);
  const dayAfter = new Date(today);
  dayAfter.setDate(today.getDate() + 2);

  const setDefaultDates = (checkinEl, checkoutEl) => {
    if (checkinEl && !checkinEl.value) {
      checkinEl.min = formatDate(today);
      checkinEl.value = formatDate(tomorrow);
    }
    if (checkoutEl && !checkoutEl.value) {
      checkoutEl.min = formatDate(tomorrow);
      checkoutEl.value = formatDate(dayAfter);
    }
  };

  setDefaultDates(
    document.getElementById("hero-checkin"),
    document.getElementById("hero-checkout")
  );
  setDefaultDates(
    document.getElementById("modal-room-checkin"),
    document.getElementById("modal-room-checkout")
  );
  const tableDateInput = document.getElementById("table-date");
  if (tableDateInput && !tableDateInput.value) {
    tableDateInput.min = formatDate(today);
    tableDateInput.value = formatDate(tomorrow);
  }

  // Mobile Menu Drawer
  const mobileToggle = document.getElementById("mobile-menu-toggle");
  const mobileDrawer = document.getElementById("mobile-drawer");
  const mobileLinks = document.querySelectorAll(".mobile-nav-link");

  if (mobileToggle && mobileDrawer) {
    mobileToggle.addEventListener("click", () => {
      const isHidden = mobileDrawer.classList.contains("hidden");
      mobileDrawer.classList.toggle("hidden", !isHidden);
      mobileToggle.setAttribute("aria-expanded", String(isHidden));
    });

    mobileLinks.forEach((link) => {
      link.addEventListener("click", () => {
        mobileDrawer.classList.add("hidden");
        mobileToggle.setAttribute("aria-expanded", "false");
      });
    });
  }

  // Modal Helpers
  const openModal = (modalEl) => {
    if (!modalEl) return;
    modalEl.classList.remove("hidden");
    modalEl.classList.add("flex");
    body.classList.add("overflow-hidden");
  };

  const closeModal = (modalEl) => {
    if (!modalEl) return;
    modalEl.classList.add("hidden");
    modalEl.classList.remove("flex");
    const anyOpen = document.querySelector(".js-modal:not(.hidden)");
    if (!anyOpen) {
      body.classList.remove("overflow-hidden");
    }
  };

  document.querySelectorAll("[data-close-modal]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const targetId = btn.getAttribute("data-close-modal");
      closeModal(document.getElementById(targetId));
    });
  });

  document.querySelectorAll(".js-modal").forEach((modal) => {
    modal.addEventListener("click", (event) => {
      if (event.target === modal) {
        closeModal(modal);
      }
    });
  });

  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape") {
      document.querySelectorAll(".js-modal:not(.hidden)").forEach(closeModal);
    }
  });

  // WhatsApp Preview Modal Controller
  const previewModal = document.getElementById("whatsapp-preview-modal");
  const previewMessageEl = document.getElementById("wa-preview-message");
  const previewLinkEl = document.getElementById("wa-preview-open-link");
  const previewNumberEl = document.getElementById("wa-preview-number");
  const copyBtn = document.getElementById("wa-copy-btn");

  const launchWhatsAppBooking = async (payload) => {
    try {
      const response = await fetch("/api/whatsapp-booking", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });
      if (!response.ok) throw new Error("Failed to prepare WhatsApp booking");
      const data = await response.json();
      if (previewMessageEl) previewMessageEl.textContent = data.message;
      if (previewLinkEl) previewLinkEl.setAttribute("href", data.url);
      if (previewNumberEl) previewNumberEl.textContent = `+${data.whatsapp_number}`;
      openModal(previewModal);
    } catch (err) {
      console.error(err);
    }
  };

  if (copyBtn && previewMessageEl) {
    const defaultLabel = copyBtn.getAttribute("data-default-label") || copyBtn.textContent;
    const copiedLabel = copyBtn.getAttribute("data-copied-label") || defaultLabel;
    copyBtn.addEventListener("click", async () => {
      try {
        await navigator.clipboard.writeText(previewMessageEl.textContent || "");
        copyBtn.textContent = copiedLabel;
        setTimeout(() => {
          copyBtn.textContent = defaultLabel;
        }, 1800);
      } catch (e) {
        console.error(e);
      }
    });
  }

  // Hero Booking Bar Form
  const heroBookingForm = document.getElementById("hero-booking-form");
  if (heroBookingForm) {
    heroBookingForm.addEventListener("submit", (event) => {
      event.preventDefault();
      const formData = new FormData(heroBookingForm);
      launchWhatsAppBooking({
        booking_type: heroBookingForm.getAttribute("data-booking-type") || "Room Stay",
        checkin: formData.get("checkin") || "",
        checkout: formData.get("checkout") || "",
        guests: formData.get("guests") || "",
        room_slug: formData.get("room_slug") || "",
        room_name: formData.get("room_slug") ? "" : (formData.get("fallback_room") || ""),
        desk_phone: formData.get("desk_phone") || "",
      });
    });
  }

  // Room Details / Booking Modal
  const roomModal = document.getElementById("room-modal");
  const roomModalImg = document.getElementById("room-modal-img");
  const roomModalCategory = document.getElementById("room-modal-category");
  const roomModalName = document.getElementById("room-modal-name");
  const roomModalSpecs = document.getElementById("room-modal-specs");
  const roomModalPrice = document.getElementById("room-modal-price");
  const roomModalDesc = document.getElementById("room-modal-desc");
  const roomModalAmenities = document.getElementById("room-modal-amenities");
  const roomModalSlugInput = document.getElementById("room-modal-slug");
  const roomModalForm = document.getElementById("room-modal-form");

  document.querySelectorAll("[data-open-room]").forEach((trigger) => {
    trigger.addEventListener("click", () => {
      const ds = trigger.dataset;
      if (roomModalImg) {
        roomModalImg.src = ds.image || "";
        roomModalImg.alt = ds.name || "";
      }
      if (roomModalCategory) roomModalCategory.textContent = ds.category || "";
      if (roomModalName) roomModalName.textContent = ds.name || "";
      if (roomModalSpecs) roomModalSpecs.textContent = ds.specs || "";
      if (roomModalPrice) roomModalPrice.textContent = ds.price || "";
      if (roomModalDesc) roomModalDesc.textContent = ds.description || "";
      if (roomModalSlugInput) roomModalSlugInput.value = ds.slug || "";

      if (roomModalAmenities) {
        roomModalAmenities.innerHTML = "";
        const items = (ds.amenities || "").split("|").filter(Boolean);
        items.forEach((item) => {
          const li = document.createElement("li");
          li.className = "flex items-center gap-2 text-sm text-tide/85";
          li.innerHTML = `<span class="inline-block w-1.5 h-1.5 rounded-full bg-tide"></span><span></span>`;
          li.querySelector("span:last-child").textContent = item;
          roomModalAmenities.appendChild(li);
        });
      }

      // Sync dates from hero booking bar if set
      const heroIn = document.getElementById("hero-checkin");
      const heroOut = document.getElementById("hero-checkout");
      const modalIn = document.getElementById("modal-room-checkin");
      const modalOut = document.getElementById("modal-room-checkout");
      if (heroIn && modalIn && heroIn.value) modalIn.value = heroIn.value;
      if (heroOut && modalOut && heroOut.value) modalOut.value = heroOut.value;

      openModal(roomModal);
    });
  });

  if (roomModalForm) {
    roomModalForm.addEventListener("submit", (event) => {
      event.preventDefault();
      const formData = new FormData(roomModalForm);
      closeModal(roomModal);
      launchWhatsAppBooking({
        booking_type: roomModalForm.getAttribute("data-booking-type") || "Room Stay",
        room_slug: formData.get("room_slug") || "",
        guest_name: formData.get("guest_name") || "",
        checkin: formData.get("checkin") || "",
        checkout: formData.get("checkout") || "",
        guests: formData.get("guests") || "",
        desk_phone: formData.get("desk_phone") || "",
        notes: formData.get("notes") || "",
      });
    });
  }

  // Quick WhatsApp Enquiry Triggers (Experiences, Offers, All Rooms)
  document.querySelectorAll("[data-wa-enquiry]").forEach((btn) => {
    btn.addEventListener("click", () => {
      launchWhatsAppBooking({
        booking_type: btn.getAttribute("data-booking-type") || "Hotel Enquiry",
        room_name: btn.getAttribute("data-topic") || "",
        desk_phone: btn.getAttribute("data-desk-phone") || "",
      });
    });
  });

  // Sample Menu Modal
  const menuModal = document.getElementById("menu-modal");
  document.querySelectorAll("[data-open-menu]").forEach((btn) => {
    btn.addEventListener("click", () => openModal(menuModal));
  });

  // Table Reservation Modal
  const tableModal = document.getElementById("table-modal");
  const tableForm = document.getElementById("table-modal-form");
  document.querySelectorAll("[data-open-table]").forEach((btn) => {
    btn.addEventListener("click", () => {
      closeModal(menuModal);
      openModal(tableModal);
    });
  });

  if (tableForm) {
    tableForm.addEventListener("submit", (event) => {
      event.preventDefault();
      const formData = new FormData(tableForm);
      closeModal(tableModal);
      launchWhatsAppBooking({
        booking_type: tableForm.getAttribute("data-booking-type") || "Restaurant Table Reservation",
        guest_name: formData.get("guest_name") || "",
        checkin: formData.get("date") || "",
        checkout: formData.get("time") || "",
        guests: formData.get("party_size") || "",
        desk_phone: formData.get("desk_phone") || "",
      });
    });
  }

  // Footer Concierge Quick Chat Form
  const footerForm = document.getElementById("footer-concierge-form");
  if (footerForm) {
    footerForm.addEventListener("submit", (event) => {
      event.preventDefault();
      const formData = new FormData(footerForm);
      const note = (formData.get("message") || "").toString().trim();
      launchWhatsAppBooking({
        booking_type: footerForm.getAttribute("data-booking-type") || "Concierge Request",
        notes: note,
      });
    });
  }

  // Guest Reviews Switcher
  const reviewCards = document.querySelectorAll("[data-review-index]");
  const reviewDots = document.querySelectorAll("[data-review-dot]");
  let activeReview = 0;

  const showReview = (idx) => {
    if (!reviewCards.length) return;
    activeReview = (idx + reviewCards.length) % reviewCards.length;
    reviewCards.forEach((card, i) => {
      card.classList.toggle("hidden", i !== activeReview);
    });
    reviewDots.forEach((dot, i) => {
      dot.classList.toggle("bg-tide", i === activeReview);
      dot.classList.toggle("bg-tide/25", i !== activeReview);
    });
  };

  document.getElementById("review-prev")?.addEventListener("click", () => {
    showReview(activeReview - 1);
  });
  document.getElementById("review-next")?.addEventListener("click", () => {
    showReview(activeReview + 1);
  });
  reviewDots.forEach((dot) => {
    dot.addEventListener("click", () => {
      const idx = Number(dot.getAttribute("data-review-dot") || 0);
      showReview(idx);
    });
  });
});
