package io.loknus.lokstep.modules;

import io.loknus.lokstep.core.LokSTEPConfig;
import io.loknus.lokstep.core.LokSTEPException;
import io.loknus.lokstep.generated.api.ApplicationsApi;
import io.loknus.lokstep.generated.api.DiscoverBlogPostApi;
import io.loknus.lokstep.generated.api.DiscoverFaqApi;
import io.loknus.lokstep.generated.api.DiscoverNewsletterApi;
import io.loknus.lokstep.generated.api.DiscoverTestimonialApi;
import io.loknus.lokstep.generated.client.ApiClient;
import io.loknus.lokstep.generated.client.ApiException;
import io.loknus.lokstep.generated.model.PaginatedBlogPostListList;
import io.loknus.lokstep.generated.model.PaginatedFAQList;
import io.loknus.lokstep.generated.model.PaginatedNewsletterListList;
import io.loknus.lokstep.generated.model.PaginatedPublicAppList;
import io.loknus.lokstep.generated.model.PaginatedTestimonialListList;
import io.loknus.lokstep.generated.model.PublicApp;
import java.util.UUID;

/** Read-only public content. Operations missing from OpenAPI raise {@link LokSTEPException}. */
public final class PublicApi {
  private final DiscoverTestimonialApi testimonials;
  private final DiscoverBlogPostApi blog;
  private final DiscoverFaqApi faq;
  private final DiscoverNewsletterApi newsletters;
  private final ApplicationsApi applications;
  private final String applicationId;

  public PublicApi(ApiClient client, LokSTEPConfig config) {
    this.testimonials = new DiscoverTestimonialApi(client);
    this.blog = new DiscoverBlogPostApi(client);
    this.faq = new DiscoverFaqApi(client);
    this.newsletters = new DiscoverNewsletterApi(client);
    this.applications = new ApplicationsApi(client);
    this.applicationId = config.getApplicationId();
  }

  public Testimonials testimonials() {
    return new Testimonials();
  }

  public Blog blog() {
    return new Blog();
  }

  public Faqs faq() {
    return new Faqs();
  }

  public Newsletters newsletters() {
    return new Newsletters();
  }

  public Products products() {
    return new Products();
  }

  public Unsupported pricing() {
    return new Unsupported("pricing");
  }

  public Unsupported features() {
    return new Unsupported("features");
  }

  public Unsupported changelog() {
    return new Unsupported("changelog");
  }

  public Unsupported announcements() {
    return new Unsupported("announcements");
  }

  public Unsupported downloads() {
    return new Unsupported("downloads");
  }

  /** Public accessor for a resource that is not in the OpenAPI contract. */
  public static final class Unsupported {
    private final String name;

    Unsupported(String name) {
      this.name = name;
    }

    public Object list() {
      throw missing(name);
    }

    public Object get() {
      throw missing(name);
    }

    private static LokSTEPException missing(String name) {
      return new LokSTEPException(
          "lokstep.public." + name + " is not in the OpenAPI contract.",
          null,
          "unsupported",
          null,
          false);
    }
  }

  public final class Testimonials {
    public PaginatedTestimonialListList list(Integer page) throws ApiException {
      return testimonials.v1PublicDiscoverTestimonialsList(applicationId, page);
    }

    public Object get(String id) throws ApiException {
      return testimonials.v1PublicDiscoverTestimonialsRetrieve(applicationId, UUID.fromString(id));
    }
  }

  public final class Blog {
    public PaginatedBlogPostListList list(Integer page) throws ApiException {
      return blog.v1PublicDiscoverBlogPostsList(applicationId, page);
    }

    public Object get(String id) throws ApiException {
      return blog.v1PublicDiscoverBlogPostsRetrieve(applicationId, UUID.fromString(id));
    }
  }

  public final class Faqs {
    public PaginatedFAQList list(Integer page) throws ApiException {
      return faq.v1PublicDiscoverFaqsList(applicationId, page);
    }

    public Object get(String id) throws ApiException {
      return faq.v1PublicDiscoverFaqsRetrieve(applicationId, UUID.fromString(id));
    }
  }

  public final class Newsletters {
    public PaginatedNewsletterListList list(Integer page) throws ApiException {
      return newsletters.v1PublicDiscoverNewslettersList(applicationId, page);
    }

    public Object get(String id) throws ApiException {
      return newsletters.v1PublicDiscoverNewslettersRetrieve(applicationId, UUID.fromString(id));
    }
  }

  public final class Products {
    public PaginatedPublicAppList list(Integer page, String search) throws ApiException {
      return applications.v1PublicAppsList(page, search);
    }

    public PublicApp get(String orgSlug, String appSlug) throws ApiException {
      return applications.v1PublicAppsRetrieve(appSlug, orgSlug);
    }
  }
}
