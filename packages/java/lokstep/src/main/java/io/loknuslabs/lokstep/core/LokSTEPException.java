package io.loknuslabs.lokstep.core;

/** Normalized error produced by the LokSTEP SDK. */
public class LokSTEPException extends RuntimeException {
  private final Integer status;
  private final String code;
  private final String requestId;
  private final boolean retryable;

  public LokSTEPException(
      String message, Integer status, String code, String requestId, boolean retryable) {
    super(message);
    this.status = status;
    this.code = code;
    this.requestId = requestId;
    this.retryable = retryable;
  }

  public Integer getStatus() {
    return status;
  }

  public String getCode() {
    return code;
  }

  public String getRequestId() {
    return requestId;
  }

  public boolean isRetryable() {
    return retryable;
  }
}
