import { run } from "./dispatch.js";

export default {
  async scheduled(controller, env) {
    // The slot's own time, not the clock: a late start must not skip a target.
    await run(controller.scheduledTime, env);
  },
};
