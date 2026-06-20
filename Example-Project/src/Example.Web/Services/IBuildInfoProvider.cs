using Example.Web.Models;

namespace Example.Web.Services;

public interface IBuildInfoProvider
{
    BuildInfo GetBuildInfo();
}
