package io.loknuslabs.lokstep.core;

/**
 * The application is private and is not accepting registrations (or trials) yet. Show the user a
 * "not ready" message instead of a generic failure.
 */
public final class RegistrationClosedException extends LokSTEPException {
  public static final String CODE = "registration_closed";

  private final String registrationMode;

  public RegistrationClosedException(
      String message, Integer status, String requestId, String registrationMode) {
    super(message, status, CODE, requestId, false);
    this.registrationMode = registrationMode == null ? "private" : registrationMode;
  }

  /** The application's registration mode, normally {@code private}. */
  public String getRegistrationMode() {
    return registrationMode;
  }
}
