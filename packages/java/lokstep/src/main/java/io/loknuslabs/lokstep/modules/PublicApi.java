package io.loknuslabs.lokstep.modules;

import io.loknuslabs.lokstep.core.LokSTEPConfig;
import io.loknuslabs.lokstep.core.LokSTEPException;
import io.loknuslabs.lokstep.generated.api.ApplicationsApi;
import io.loknuslabs.lokstep.generated.api.BuildsApi;
import io.loknuslabs.lokstep.generated.api.DiscoverBlogPostApi;
import io.loknuslabs.lokstep.generated.api.DiscoverFaqApi;
import io.loknuslabs.lokstep.generated.api.DiscoverNewsletterApi;
import io.loknuslabs.lokstep.generated.api.DiscoverTestimonialApi;
import io.loknuslabs.lokstep.generated.client.ApiClient;
import io.loknuslabs.lokstep.generated.client.ApiException;
import io.loknuslabs.lokstep.generated.model.PaginatedBlogPostListList;
import io.loknuslabs.lokstep.generated.model.PaginatedFAQList;
import io.loknuslabs.lokstep.generated.model.PaginatedNewsletterListList;
import io.loknuslabs.lokstep.generated.model.PaginatedPublicAppList;
import io.loknuslabs.lokstep.generated.model.PaginatedPublicBuildDownloadList;
import io.loknuslabs.lokstep.generated.model.PaginatedPublicCategoryList;
import io.loknuslabs.lokstep.generated.model.PaginatedTestimonialListList;
import io.loknuslabs.lokstep.generated.model.PublicApp;
import io.loknuslabs.lokstep.generated.model.PublicBuildDownload;
import java.util.UUID;

/** Read-only public content. Operations missing from OpenAPI raise {@link LokSTEPException}. */
public final class PublicApi {
  private final DiscoverTestimonialApi testimonials;
  private final DiscoverBlogPostApi blog;
  private final DiscoverFaqApi faq;
  private final DiscoverNewsletterApi newsletters;
  private final ApplicationsApi applications;
  private final BuildsApi builds;
  private final String applicationId;

  public PublicApi(ApiClient client, LokSTEPConfig config) {
    this.testimonials = new DiscoverTestimonialApi(client);
    this.blog = new DiscoverBlogPostApi(client);
    this.faq = new DiscoverFaqApi(client);
    this.newsletters = new DiscoverNewsletterApi(client);
    this.applications = new ApplicationsApi(client);
    this.builds = new BuildsApi(client);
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

  /** The whole stable release history, newest first, with release notes. */
  public PublicBuilds changelog() {
    return new PublicBuilds(false);
  }

  public Unsupported announcements() {
    return new Unsupported("announcements");
  }

  /** The newest stable build for each component and platform. */
  public PublicBuilds downloads() {
    return new PublicBuilds(true);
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

  public final class PublicBuilds {
    private final boolean latest;

    PublicBuilds(boolean latest) {
      this.latest = latest;
    }

    /** Any filter may be {@code null}. */
    public PaginatedPublicBuildDownloadList list(
        String component, String platform, Integer page, Integer pageSize) throws ApiException {
      return builds.v1PublicBuildsList(
          applicationId, component, latest ? Boolean.TRUE : null, page, pageSize, platform);
    }

    public PublicBuildDownload get(String id) throws ApiException {
      return builds.v1PublicBuildsRetrieve(applicationId, UUID.fromString(id));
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
      return blog.v1PublicDiscoverBlogPostsList(applicationId, null, page);
    }

    /** Only the entries of one category. */
    public PaginatedBlogPostListList listByCategory(String category, Integer page)
        throws ApiException {
      return blog.v1PublicDiscoverBlogPostsList(applicationId, UUID.fromString(category), page);
    }

    /** The categories with at least one published entry, in their order. Needs API 1.13.0. */
    public PaginatedPublicCategoryList categories(Integer page) throws ApiException {
      return blog.v1PublicDiscoverBlogCategoriesList(applicationId, page);
    }

    public Object get(String id) throws ApiException {
      return blog.v1PublicDiscoverBlogPostsRetrieve(applicationId, UUID.fromString(id));
    }
  }

  public final class Faqs {
    public PaginatedFAQList list(Integer page) throws ApiException {
      return faq.v1PublicDiscoverFaqsList(applicationId, null, page);
    }

    /** Only the entries of one category. */
    public PaginatedFAQList listByCategory(String category, Integer page) throws ApiException {
      return faq.v1PublicDiscoverFaqsList(applicationId, UUID.fromString(category), page);
    }

    /** The categories with at least one published entry, in their order. Needs API 1.13.0. */
    public PaginatedPublicCategoryList categories(Integer page) throws ApiException {
      return faq.v1PublicDiscoverFaqCategoriesList(applicationId, page);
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
      return applications.v1PublicAppsList(null, page, search);
    }

    public PublicApp get(String orgSlug, String appSlug) throws ApiException {
      return applications.v1PublicAppsRetrieve(appSlug, orgSlug);
    }
  }
}
